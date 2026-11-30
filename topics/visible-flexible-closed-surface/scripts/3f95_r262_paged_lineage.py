"""Retry the original acceptance identities from the checked inputs on a file-backed band."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--shared', type=Path, required=True, help='Existing true G12 input directory')
parser.add_argument('--work', type=Path, required=True)
parser.add_argument('--scripts', type=Path, required=True)
parser.add_argument('--mapped-source', type=Path, help='Reusable original coefficient mapping')
parser.add_argument('--band-directory', type=Path, help='Temporary disk-backed single-band directory')
parser.add_argument('--through', type=int, default=4, choices=(1,2,3,4))
args = parser.parse_args()
shared = args.shared.resolve()
work = args.work.resolve()
scripts = args.scripts.resolve()
work.mkdir(parents=True, exist_ok=True)
os.environ['R262_MAPPED_SOURCE'] = str((args.mapped_source or (work/'source-maps')).resolve())
os.environ['R262_PAGED_WORK'] = str((args.band_directory or (work/'temporary-bands')).resolve())
if work == shared:
    raise ValueError('Use a separate output lineage')
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','MALLOC_ARENA_MAX'):
    os.environ[k] = '1'
def link(name):
    src = (shared/name).resolve(strict=True)
    dest = work/name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        dest.symlink_to(src, target_is_directory=src.is_dir())
    elif dest.resolve() != src:
        raise ValueError('Expected the original cold input for ' + str(name))
for name in ('m12-prefix-data.npz.gz','h487-base','zero-binding.json','zero-binding.json.field.npz'):
    link(name)
stages = ('h2-cold-cache-01','h2-c2-02','h2-c2-m48-03','h2-c2-m48-g12-04r1')
for stage in stages:
    (work/stage).mkdir(exist_ok=True)
for stage in stages[1:]:
    link(Path(stage)/'grid.json')
for name in ('exact-tail-queries.json','exact-tail-queries.json.npz'):
    link(Path(stages[-1])/name)
native = scripts/'3f95_r262_paged_original_lapack.py'
with native.open('rb') as source:
    if hashlib.file_digest(source, 'sha256').hexdigest() != 'c77ef0af6ad5e26c271b8a8ec5f7bf94c2313850d32bd795925a570698039bd4':
        raise ValueError('Changed native band consumer')
resume = scripts/'3f95_r262_resume_fields.py'
call = subprocess.run
def run(cmd, *ar, **kw):
    if len(cmd) > 2 and Path(cmd[2]).name == '3f95_r262_stream_linear.py':
        cmd = list(cmd)
        stage = Path(cmd[cmd.index('--out')+1]).parent.name
        if stage not in stages:
            raise ValueError('Unknown native physical stage')
        cmd[2] = str(native)
        folder = work/'technical'/stage
        folder.mkdir(exist_ok=True, parents=True)
        os.environ['R262_FRONTAL_WORK'] = str(folder)
        print('paged original', stage, flush=True)
    return call(cmd,*ar,**kw)
subprocess.run = run
sys.argv = [str(resume),'--work',str(work),'--scripts',str(scripts),'--single-band',
            '--historical-only','--through',str(args.through)]
runpy.run_path(str(resume),run_name='__main__')
