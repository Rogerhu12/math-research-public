"""Recover a bounded #25 failure reason on Actions and retry its unchanged strict continuation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

BASE=Path(__file__).resolve().parents[1]
RUN='47054153314'
JOB=144073334529
CASE='contact-F15-h060-30deg-source-angular-two-parents'
HASHES={
    'scripts/contact_F15_30deg_fine_4f20805d.py':'98f2df37f7b7a23773708953c47c0be5d3e3b09c3a278818b0f5173a35821c73',
    'scripts/contact_F15_source_angular_4f20805d.py':'ae633dd7b7216a3240292434aaf3c99d03ca1496bc413712838170818eeb7bd3',
    'parameters/contact_F15_source_angular_4f20805d.json':'cf04a64a87a91a3135a8c28b30716fe82713ee06bdeae2b402da4532243c2cef',
    'results/runs/'+RUN+'/extension-1-'+CASE+'/run.json':'5aaa70027726f0ce43b6c4dd2cead102c5e979f28c08d7ab77a6df2c5ce207a3'}
ERROR=re.compile(r'\b(ValueError|KeyError|FileNotFoundError|RuntimeError|TypeError|AttributeError|ImportError|NameError|AssertionError|IndexError|OSError|CalledProcessError):\s*(.*)$')
FILE=re.compile(r'File "([^"]+)", line (\d+), in ([A-Za-z0-9_<>,.]+)')
SENSITIVE=re.compile(r'https?://|authorization|bearer |github_pat_|gh[pousr]_',re.I)


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def save(path,body):
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(body,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def summarize(stream):
    stream.seek(0)
    h=hashlib.sha256();examples=[];frames=[];size=0
    for raw in stream:
        h.update(raw);size+=len(raw)
        line=raw.decode('utf-8','replace')
        if 'Traceback (most recent call last)' in line:
            frames=[]
        frame=FILE.search(line)
        if frame:
            frames.append([Path(frame.group(1)).name,int(frame.group(2)),frame.group(3)])
            frames=frames[-3:]
        match=ERROR.search(line)
        if match:
            error=match.group(2).strip()
            if SENSITIVE.search(error) or match.group(1)=='CalledProcessError':
                error='Command or remote-access details omitted'
            examples.append({'type':match.group(1),'message':error[:260],'frames':frames})
            examples=examples[-8:]
    return dict(bytes=size,sha256=h.hexdigest(),exceptions=examples)


def previous(out):
    env=os.environ.copy()
    if env.get('HELD10_GH_TOKEN'):
        env['GH_TOKEN']=env['HELD10_GH_TOKEN']
    record=dict(job_id=JOB,run=RUN)
    try:
        with tempfile.TemporaryFile() as stream:
            cmd=['gh','api','repos/Rogerhu12/math-research-public/actions/jobs/'+str(JOB)+'/logs']
            proc=subprocess.run(cmd,env=env,stdout=stream,stderr=subprocess.DEVNULL,timeout=75)
            record['fetch_exit']=proc.returncode
            if proc.returncode==0:
                record.update(summarize(stream))
    except (OSError,subprocess.TimeoutExpired) as err:
        record['fetch_error_type']=type(err).__name__
    save(out/'previous_failure_small.json',record)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes-per-parent',type=float,default=135.)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    for key,expected in HASHES.items():
        if digest(BASE/key)!=expected:
            raise ValueError('Different frozen continuation or failed-job receipt '+key)
    previous(a.out)
    result=dict(schema='q151-F15-angular-512-two-physical-parents-v1',
                plan_sha256=HASHES['parameters/contact_F15_source_angular_4f20805d.json'],
                driver_sha256=digest(Path(__file__)),strict_physical_driver_sha256=HASHES['scripts/contact_F15_30deg_fine_4f20805d.py'],
                previous_failure_receipt_sha256=digest(a.out/'previous_failure_small.json'),states={})
    for direction in ('increasing','decreasing'):
        out=a.out/direction;out.mkdir(exist_ok=True)
        argv=[sys.executable,str(BASE/'scripts/contact_F15_30deg_fine_4f20805d.py'),
              '--cache',str(a.cache),'--grid-dir',str(a.grid_dir),'--out',str(out),'--direction',direction,
              '--authenticated-angular','--rules','g5t512','--source-final-check','angular',
              '--kernel-cache-mib',str(a.kernel_cache_mib),'--tile-rings',str(a.tile_rings),'--minutes',str(a.minutes_per_parent)]
        with tempfile.TemporaryFile() as err:
            proc=subprocess.run(argv,stderr=err)
            failure=summarize(err)
        state=result['states'][direction]=dict(exit_code=proc.returncode)
        if proc.returncode:
            save(out/'failure_small.json',failure)
            state['failure_small_sha256']=digest(out/'failure_small.json')
        if (out/'summary.json').is_file():
            head=json.loads((out/'summary.json').read_bytes())
            state['summary_sha256']=digest(out/'summary.json')
            for key in ('stage','angular_parent','physical_equilibrium_attempts','rules','source_final_same_field','targeted_angular_readback'):
                if key in head:
                    state[key]=head[key]
        save(a.out/'angular_pair_summary.json',result)
    return int(any(v['exit_code'] or v.get('stage')!='complete' for v in result['states'].values()))


if __name__=='__main__':
    sys.exit(main())
