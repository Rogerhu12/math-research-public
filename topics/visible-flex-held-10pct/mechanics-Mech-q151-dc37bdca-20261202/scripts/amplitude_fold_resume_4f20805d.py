"""Verify an interrupted original fold archive and resume its immutable solver and section cache."""
import argparse
from contextlib import contextmanager
import hashlib
from importlib.metadata import version
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

import numpy as np


RUN='46931697963'
REV='fa0a95e4e175de96e00964c071820d20b799863f'
TASK=Path('topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202')
WORKFLOW='.github/workflows/mechanics-q151-extension-4f20805d.yml'
SCRIPTS=('amplitude_folds_4f20805d.py','amplitude_paths_4f20805d.py','free_shell_4f20805d.py',
         'q151_ritz.py','q151_geometry.py','ritz_tangent.py')
INPUTS=('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),*map(str,args)])


@contextmanager
def original_source(base,scratch):
    repo=Path(git(base,'rev-parse','--show-toplevel').decode().strip())
    if subprocess.run(['git','-C',str(repo),'cat-file','-e',REV+'^{commit}'],capture_output=True).returncode:
        git(repo,'fetch','--depth=1','--filter=blob:none','--no-tags','origin',REV)
    tree=scratch/'pinned'
    git(repo,'worktree','add','--detach','--no-checkout',tree,REV)
    try:
        # Reproduce the original sparse workflow's shared geometry dependencies.
        workflow=git(repo,'show',REV+':'+WORKFLOW).decode()
        deps=re.findall(r'^\s*/(topics/visible-flex-held-10pct/scripts/[A-Za-z0-9_./-]+\.py)\s*$',workflow,re.M)
        if not deps:
            raise ValueError('The original sparse geometry dependency list was not found')
        files=[TASK/'scripts'/n for n in SCRIPTS]+[Path(n) for n in deps]
        files += [TASK/'parameters/extension_jobs_4f20805d.json',TASK/'requirements.txt']
        for path in files:
            dest=tree/path
            dest.parent.mkdir(exist_ok=True,parents=True)
            dest.write_bytes(git(repo,'show',REV+':'+path.as_posix()))
        if git(tree,'rev-parse','HEAD').decode().strip()!=REV:
            raise ValueError('Wrong immutable solver revision')
        yield tree/TASK
    finally:
        git(repo,'worktree','remove','--force',tree)


def solver_args(words):
    # Frozen original fa0a95e4 parser. Its six source hashes enter the cache key.
    p=argparse.ArgumentParser(add_help=False)
    for name in ('cache','grid-dir','out','checkpoint-dir'):
        p.add_argument('--'+name,required=True)
    for name,value in [('grid','8,48,5,5'),('angle',90.),('seed-h',.2),('seed-c',.84),
                       ('c-bounds','.38,1.03'),('h-bounds','.035,1.3'),('delta-c',.006),
                       ('bracket-fraction',.01),('maxiter',550)]:
        p.add_argument('--'+name,type=type(value),default=value)
    values=vars(p.parse_args(words))
    return {k:v for k,v in values.items() if k not in ('cache','grid_dir','out','checkpoint_dir')}


def recover(a,signature,receipt,dest):
    if file_sha(a.archive)!=a.archive_sha256:
        raise ValueError('Archive digest differs')
    states={}
    serials=set()
    for member,info in receipt['outputs'].items():
        if not member.startswith('states/') or not member.endswith('.npz'):
            continue
        path=Path(member)
        if (len(path.parts)!=3 or path.parts[1]!=signature or
            not re.fullmatch(r'[0-9a-f]{24}\.npz',path.name)):
            raise ValueError('Unrecognized saved section/signature: '+member)
        states[member]=info
    if not states:
        raise ValueError('No signed fixed sections survived')
    with zipfile.ZipFile(a.archive) as archive:
        if len(archive.namelist())!=len(set(archive.namelist())):
            raise ValueError('Repeated names in the archive')
        if {n for n in archive.namelist() if n.startswith('states/') and n.endswith('.npz')}!=set(states):
            raise ValueError('Partial archive and run receipt describe different field sets')
        for member,info in states.items():
            data=archive.read(member)
            if len(data)!=info['bytes'] or sha(data)!=info['sha256']:
                raise ValueError('NPZ bytes differ: '+member)
            with np.load(io.BytesIO(data),allow_pickle=False) as z:
                keys=('key','record','order','x')
                if set(z.files)!=set(keys):
                    raise ValueError('Unexpected checkpoint arrays')
                array_hashes={k+'.npy':sha(z[k].tobytes()) for k in keys}
                if array_hashes!=info['npy_raw_payload_sha256']:
                    raise ValueError('Coefficient or metadata array differs: '+member)
                name=sha(str(z['key']).encode())[:24]+'.npz'
                h,c,tangent=json.loads(str(z['key']))
                record=json.loads(str(z['record']))
                order=int(z['order'])
                if (name!=Path(member).name or order in serials or not np.isfinite([h,c]).all()
                    or h<=0 or type(tangent) is not bool or not record['stationary']
                    or record['constraint_residual_mm']>1e-8 or record['registration_min_eigen_mm2']<=0
                    or not np.isfinite(z['x']).all() or z['x'].ndim!=1):
                    raise ValueError('Invalid saved numerical section: '+member)
                serials.add(order)
            dst=dest/member
            dst.parent.mkdir(parents=True,exist_ok=True)
            if dst.exists() and file_sha(dst)!=info['sha256']:
                raise ValueError('Different checkpoint at destination: '+member)
            if not dst.exists():
                tmp=dst.with_suffix('.tmp')
                tmp.write_bytes(data)
                tmp.replace(dst)
    if serials!=set(range(1,len(states)+1)):
        raise ValueError('Saved serial order is incomplete')
    return dict(verified_sections=len(states),first_order=min(serials),last_order=max(serials),
                member_listing_sha256=sha(json.dumps(states,sort_keys=True).encode()))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--case',choices=('fold-a90-K17M7','fold-a90-K21','fold-a90-K25'),default='fold-a90-K25')
    p.add_argument('--artifact-id',type=int,required=True)
    p.add_argument('--archive-sha256',required=True)
    p.add_argument('--receipt-sha256',required=True)
    p.add_argument('--archive',type=Path)
    p.add_argument('--resume-solve',action='store_true')
    a=p.parse_args()
    rpath=a.base/'results/runs'/RUN/('extension-1-'+a.case)/'run.json'
    if file_sha(rpath)!=a.receipt_sha256:
        raise ValueError('Source run receipt differs')
    r=json.loads(rpath.read_bytes())
    if (str(r['run_id']),r['case'],r['source_sha'],str(r['attempt']))!=(RUN,a.case,REV,'1'):
        raise ValueError('Expected the immutable original fold case')
    if a.resume_solve and (r['solver_step']=='success' or 'fold.json' in r['outputs']):
        raise ValueError('This source already has a finished fold receipt')
    with tempfile.TemporaryDirectory(prefix='q151-fold-resume-') as td:
        tmp=Path(td)
        if a.archive is None:
            fetch=a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
            subprocess.run([sys.executable,str(fetch),'--out',td,str(a.artifact_id)],check=True)
            a.archive=tmp/(str(a.artifact_id)+'.zip')
        with original_source(a.base,tmp) as original:
            request=original/'parameters/extension_jobs_4f20805d.json'
            spec,=[j for j in json.loads(request.read_bytes())['jobs'] if j['name']==a.case]
            if spec!=r['job'] or file_sha(request)!=r['request_sha256'] or spec['script']!=SCRIPTS[0]:
                raise ValueError('Original invocation differs')
            versions={}
            for line in (original/'requirements.txt').read_text().splitlines():
                name,expected=line.split('==')
                versions[name]=version(name)
                if versions[name]!=expected:
                    raise ValueError('Pinned numerical package differs: '+name)
            scripts={name:file_sha(original/'scripts'/name) for name in SCRIPTS}
            inputs={name:file_sha(a.cache/name) for name in INPUTS}
            if scripts[SCRIPTS[0]]!=r['script_sha256'] or any(inputs[k]!=r['source_fields_sha256'][k] for k in INPUTS):
                raise ValueError('Source script or source fields differ')
            args=spec['args']
            settings=solver_args(args)
            identity=json.dumps([settings,scripts,inputs],sort_keys=True)
            sign=sha(identity.encode())[:20]
            a.out.mkdir(parents=True,exist_ok=True)
            if (a.out/'states').exists():
                raise ValueError('Use a new output directory so the original history is unambiguous')
            rec=recover(a,sign,r,a.out)
            rec.update(schema='q151-original-fold-resume-4f20805d-v1',source_run=RUN,original_case=a.case,
                       source_solver_revision=REV,source_job=spec,source_receipt_sha256=a.receipt_sha256,
                       source_artifact_id=a.artifact_id,source_archive_sha256=a.archive_sha256,script_sha256=scripts,
                       source_inputs=inputs,original_settings=settings,cache_directory_signature=sign,
                       numerical_environment=versions,python=sys.version,restore_only=not a.resume_solve)
            dest=a.out/'fold_restore.json'
            dest.write_text(json.dumps(rec,indent=2)+'\n')
            if a.resume_solve:
                paths={'{cache}':a.cache.resolve(),'{grid}':a.grid_dir.resolve(),'{out}':a.out.resolve()}
                for key,value in paths.items():
                    args=[v.replace(key,str(value)) for v in args]
                subprocess.run([sys.executable,str(original/'scripts'/spec['script']),*args],cwd=original,check=True)
                final=json.loads((a.out/'fold.json').read_bytes())
                if final.get('restored_sections')!=rec['verified_sections']:
                    raise ValueError('Original solver did not acknowledge the recovered history')


if __name__=='__main__':
    main()
