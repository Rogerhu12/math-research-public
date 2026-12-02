"""Run the frozen 4f20805d postprocessors in private temporary directories.

python scripts/software_receipt_checks_4f20805d.py --out /tmp/q151-software-4f20805d
The caller can publish the resulting JSON as a standalone 4f20805d software receipt.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import tempfile
import time

BASE = Path(__file__).resolve().parent.parent
MANIFEST = 'parameters/software_receipt_checks_4f20805d.json'
MANIFEST_SHA = '59182a6f4c726722d42ad5556a9a19743710415797b9e62024cb3599408d7efe'
RECEIPT = 'software_receipt_checks_4f20805d.json'
PROGRAMS = {
    'levels':'contact_observed_tables_4f20805d.py',
    'partial':'contact_partial_outward_4f20805d.py',
    'family':'contact_phase_controls_summary_4f20805d.py',
    'free_h060':'free_paths_verify_observed_4f20805d.py',
    'free_h010':'free_paths_verify_observed_4f20805d.py',
}
IMPORTS = {'contact_observed_tables_4f20805d.py','contact_compare_4f20805d.py'}
WALL_SECONDS = 23.
REQUIRED_FREE = 768*1024**2
RUNNER = ("import runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,p); "
          "sys.argv.pop(0); runpy.run_path(sys.argv[0],run_name='__main__')")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def free_memory():
    fields = dict((line.split(':')[0],line.split(':')[1]) for line in Path('/proc/meminfo').read_text().splitlines())
    available = int(fields['MemAvailable'].split()[0])*1024
    root = Path('/sys/fs/cgroup')
    pairs = [(root/'memory.max',root/'memory.current'),
             (root/'memory/memory.limit_in_bytes',root/'memory/memory.usage_in_bytes')]
    for high,current in pairs:
        if high.is_file() and current.is_file():
            cap = high.read_text().strip()
            if cap.isdigit():
                available = min(available,int(cap)-int(current.read_text()))
    return max(0,available)


def atomic(path,doc):
    fd,name=tempfile.mkstemp(dir=path.parent,suffix='.tmp',prefix='q151-software-')
    try:
        with os.fdopen(fd,'w') as out:
            json.dump(doc,out,indent=2,allow_nan=False)
            out.write('\n')
        os.replace(name,path)
    finally:
        Path(name).unlink(missing_ok=True)


def limited():
    os.nice(19)
    resource.setrlimit(resource.RLIMIT_CPU,(9,10))
    resource.setrlimit(resource.RLIMIT_FSIZE,(2*1024**2,2*1024**2))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))


def copy_checked(base,target,path,meta):
    part=Path(path)
    if part.is_absolute() or '..' in part.parts or part.parts[0] not in ('scripts','results','parameters'):
        raise ValueError('Invalid frozen path')
    obj=base/part
    if obj.is_symlink() or not obj.resolve().is_relative_to(base) or meta['bytes']>1_000_000:
        raise ValueError('Unsafe frozen member')
    if obj.stat().st_size!=meta['bytes']:
        raise ValueError('Byte count changed: '+path)
    raw=obj.read_bytes()
    if digest(raw)!=meta['sha256']:
        raise ValueError('SHA-256 changed: '+path)
    dest=target/part
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(raw)


def check_one(base, spec, hashes, deadline):
    key=spec['id']
    script=spec['script']
    if script!='scripts/'+PROGRAMS[key] or any(i not in {'scripts/'+s for s in IMPORTS} for i in spec['local_imports']):
        raise ValueError('Unrecognized script entry')
    members=[script,*spec['local_imports'],*spec['data']]
    out=dict(status='unattempted',script=script,source_sha256={s:hashes[s]['sha256'] for s in members if s.startswith('scripts/')},
             input_sha256={s:hashes[s]['sha256'] for s in spec['data']},exit_code=None,elapsed_seconds=None)
    t=time.monotonic()
    if deadline-t<2.:
        return {**out,'status':'skipped_budget'}
    try:
        out['available_bytes_before']=free_memory()
        if out['available_bytes_before']<REQUIRED_FREE:
            return {**out,'status':'skipped_memory'}
        with tempfile.TemporaryDirectory(prefix='q151-4f-software-') as td:
            tmp=Path(td)
            for name in members:
                copy_checked(base,tmp,name,hashes[name])
            out['all_inputs_copied_and_verified']=True
            args=['--base',str(tmp)]
            if key.startswith('free_'):
                args.append(str(tmp/spec['data'][0]))
            else:
                args+=['--out',str(tmp/'generated'),'--verify-directory',str(tmp/'results')]
            env={'PATH':os.defpath,'LANG':'C.UTF-8','LC_ALL':'C.UTF-8','HOME':str(tmp),'TMPDIR':str(tmp),
                 **dict.fromkeys(('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS',
                                  'BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'),'1')}
            cap = min(deadline-time.monotonic()-.25,9.)
            if cap<.25:
                return {**out,'status':'skipped_budget'}
            with (tmp/'console.txt').open('w+b') as console:
                p=subprocess.Popen([sys.executable,'-I','-B','-c',RUNNER,str(tmp/'scripts'),str(tmp/script),*args],
                                   cwd=tmp,env=env,stdin=subprocess.DEVNULL,stdout=console,stderr=subprocess.STDOUT,preexec_fn=limited)
                try:
                    p.wait(timeout=cap)
                    out['status']='passed' if p.returncode==0 else 'failed'
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()
                    out['status']='timed_out'
                out['exit_code']=p.returncode
                size=console.tell()
                console.seek(max(0,size-1600))
                out['output_tail']=console.read(1600).decode('utf-8',errors='replace')
    except (OSError,ValueError) as e:
        out.update(status='input_or_runtime_error',error=str(e)[:500])
    out['elapsed_seconds']=round(time.monotonic()-t,4)
    return out


def worker(base,out,deadline):
    config=(base/MANIFEST).read_bytes()
    if digest(config)!=MANIFEST_SHA:
        raise ValueError('Frozen manifest SHA-256 differs')
    cfg=json.loads(config)
    spec=cfg['checks']
    if [s['id'] for s in spec]!=list(PROGRAMS):
        raise ValueError('Frozen check set differs')
    target=out/RECEIPT
    own_sha=digest(Path(__file__).read_bytes())
    doc=dict(schema='q151-read-only-software-receipt-v1',scope='Five checks of signed small outputs; no shell equilibrium or field integration.',
             helper_sha256=own_sha,manifest_sha256=MANIFEST_SHA,elapsed_cap_seconds=WALL_SECONDS,
             threshold_available_bytes=REQUIRED_FREE,checks={},optional_skipped={
                 'yaw_formula_check':'The production solver import closure is outside this small-text source manifest.',
                 'F90.self_test':'The upstream geometry import closure is outside this small-text source manifest.'})
    if target.is_file():
        prior=json.loads(target.read_bytes())
        if (prior.get('helper_sha256'),prior.get('manifest_sha256'))==(own_sha,MANIFEST_SHA):
            doc=prior
    for s in spec:
        key=s['id']
        if doc['checks'].get(key,{}).get('status') in ('passed','failed'):
            continue
        doc['checks'][key]=check_one(base,s,cfg['input_sha256'],deadline)
        atomic(target,doc)
    return 0


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--base',type=Path,default=BASE)
    a.add_argument('--out',required=True,type=Path)
    args=a.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    with (args.out/'.software_checks_4f20805d.lock').open('a') as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        # An independent process group gives the entire operation a hard wall limit,
        # including temporary-directory cleanup and local filesystem I/O.
        pid=os.fork()
        if pid==0:
            os.setsid()
            os.nice(19)
            try:
                result=worker(args.base.resolve(),args.out.resolve(),start+WALL_SECONDS-1.)
            except Exception as e:
                print(type(e).__name__,str(e)[:450],file=sys.stderr,flush=True)
                result=1
            os._exit(result)
        while time.monotonic()-start<WALL_SECONDS:
            done,status=os.waitpid(pid,os.WNOHANG)
            if done:
                return os.waitstatus_to_exitcode(status)
            time.sleep(.05)
        try:
            os.killpg(pid,signal.SIGKILL)
        except ProcessLookupError:
            try:
                os.kill(pid,signal.SIGKILL)
            except ProcessLookupError:
                pass
        os.waitpid(pid,0)
        return 124


if __name__=='__main__':
    sys.exit(main())
