"""Reproduce nine read-only software checks from pinned small source files and numerical receipts.

python scripts/software_suite_4f20805d.py --list-inputs
python scripts/software_suite_4f20805d.py --out /tmp/q151-software-suite
The list is relative to the engineering directory. No checkpoint arrays are required.
"""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

BASE=Path(__file__).resolve().parent.parent
SUITE='parameters/software_suite_4f20805d.json'
CLOSED='parameters/software_receipt_checks_4f20805d.json'
PIN='378947e325e9c99f990acc56c472a242d0fe5ece27ddd1058d9b56c7066a5f1d'
CLOSED_PIN='59182a6f4c726722d42ad5556a9a19743710415797b9e62024cb3599408d7efe'
UPSTREAM = {
    '../results/R152-q151-material-chord-and-whole-phase-geometry.md',
    '../results/R154-q151-whole-material-and-image-distance.md',
}
LABELS=('closed','zero','h020','competitors','feasible')
LIMITS=(29,13,28,20,11)
CAP=115.
STEM='free_shell_H010_H060_competitors_4f20805d'
RUNNER=("import runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,p); "
        "sys.argv.pop(0); runpy.run_path(sys.argv[0],run_name='__main__')")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifests(base):
    def pinned(path,sha):
        raw=(base/path).read_bytes()
        if digest(raw)!=sha:
            raise ValueError('Manifest source mismatch: '+path)
        return json.loads(raw)
    suite=pinned(SUITE,PIN)
    prior=pinned(CLOSED,CLOSED_PIN)
    if tuple(suite['checks'])!=LABELS or suite['closed_manifest_sha256']!=CLOSED_PIN:
        raise ValueError('Unexpected set of software checks')
    entries=dict(prior['input_sha256'])
    for name,row in suite['signed_members'].items():
        if name in entries and entries[name]!=row:
            raise ValueError('Inconsistent signed member: '+name)
        entries[name]=row
    checks=suite['checks']
    checks['closed']=[*checks['closed'],*prior['input_sha256']]
    return entries,checks


def write_receipt(path,doc):
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(doc,indent=2,allow_nan=False)+'\n')
    os.replace(temp,path)


def copy_member(base,scratch,key,expected):
    rel=Path(key)
    upstream=key in UPSTREAM
    if not upstream and (rel.is_absolute() or '..' in rel.parts or rel.parts[0] not in ('scripts','parameters','results')):
        raise ValueError('Unsafe file path')
    src=base/rel
    allowed=base.parent/'results' if upstream else base
    if src.is_symlink() or not src.resolve().is_relative_to(allowed):
        raise ValueError('Unsafe source: '+key)
    if expected['bytes']>1_000_000 or src.stat().st_size!=expected['bytes']:
        raise ValueError('Unexpected size: '+key)
    raw=src.read_bytes()
    got=digest(raw)
    if got!=expected['sha256']:
        raise ValueError('Unexpected digest: '+key+' '+got)
    dst=scratch/rel
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_bytes(raw)
    return got


def as_table(path):
    with path.open(newline='') as f:
        csv_reader=csv.DictReader(f)
        return csv_reader.fieldnames,list(csv_reader)


def check_competitors(gen,base):
    name=STEM+'.csv'
    ref=base/'results'/name
    header,old=as_table(ref)
    actual,new=as_table(gen/name)
    if header!=actual or len(old)!=324 or len(new)!=len(old):
        raise ValueError('Two-thickness competitor CSV coverage differs')
    differences={}
    branch_counts={}
    for i,(a,b) in enumerate(zip(old,new)):
        branch_counts[b['kind']]=branch_counts.get(b['kind'],0)+1
        for key in header:
            if key in ('kind','branch') or a[key]=='' or b[key]=='':
                if a[key]!=b[key]:
                    raise ValueError(f'Competitor identity/missing entry at {i} {key}')
                continue
            x,y=float(a[key]),float(b[key])
            if not math.isclose(x,y,rel_tol=2e-11,abs_tol=2e-15):
                raise ValueError(f'Competitor value differs at {i} {key}: {x} {y}')
            differences[key]=max(differences.get(key,0.),abs(x-y))
    if branch_counts!={'amplitude':250,'cycle':74}:
        raise ValueError('Expected matched control paths')
    a=json.loads((base/'results'/(STEM+'.json')).read_bytes())
    b=json.loads((gen/(STEM+'.json')).read_bytes())
    if a['source_sha256']!=b['source_sha256'] or a['reader_sha256']!=b['reader_sha256']:
        raise ValueError('Competitor calculation source changed')
    for label,expected in [('amplitude',248),('cycle',70)]:
        for kind in ('native','fine'):
            stats=b['pairs'][label][kind]
            if stats['violations']!=0 or stats['both_strict_gains']!=expected:
                raise ValueError('Competitor sign/threshold counts changed')
            for key,x in a['pairs'][label][kind].items():
                if not math.isclose(x,stats[key],rel_tol=2e-13,abs_tol=1e-30):
                    raise ValueError('Competitor summary differs: '+key)
    return dict(rows=branch_counts,compared_columns=len(header),max_abs_difference_by_column=differences,
                zero_violation_threshold_J=b['tolerance_J'],both_strict_gains=dict(amplitude=248,cycle=70),
                generated_csv_sha256=digest((gen/name).read_bytes()),published_csv_sha256=digest(ref.read_bytes()),
                generated_summary_sha256=digest((gen/(STEM+'.json')).read_bytes()))


def execute(key,paths,base,entries,tmp,out,remaining):
    start=time.monotonic()
    public_args={'closed':['--base','{base}','--out','{out}'],'zero':['--check'],
                 'h020':['--base','{base}'],'competitors':['--out','{temp}'],'feasible':[]}[key]
    rec=dict(script=paths[0],argv=public_args,status='not_started',process_exit=None,
             source_sha256={},input_sha256={})
    try:
        root=tmp/key/'base'
        generated=tmp/key/'generated'
        generated.mkdir(parents=True)
        for member in dict.fromkeys(paths):
            who=rec['source_sha256'] if member.startswith('scripts/') else rec['input_sha256']
            who[member]=copy_member(base,root,member,entries[member])
        rec['all_inputs_verified']=True
        dest={'{base}':str(root),'{out}':str(out),'{temp}':str(generated)}
        command=[sys.executable,'-I','-B','-c',RUNNER,str(root/'scripts'),str(root/paths[0]),
                 *(dest.get(x,x) for x in public_args)]
        env={'LANG':'C.UTF-8','LC_ALL':'C.UTF-8','PATH':os.defpath,'TMPDIR':str(tmp),
             **dict.fromkeys(('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS',
                              'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'),'1')}
        duration=min(LIMITS[LABELS.index(key)],remaining-(time.monotonic()-start)-1.)
        if duration<.5:
            rec['status']='skipped_total_deadline'
            return rec
        with (tmp/key/'console').open('w+b') as log:
            child=subprocess.Popen(command,cwd=root,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,
                                   env=env,start_new_session=True)
            try:
                child.wait(timeout=duration)
                rec['status']='passed' if child.returncode==0 else 'failed_subprocess'
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(child.pid,signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait()
                rec['status']='timed_out'
            rec['process_exit']=child.returncode
            end=log.tell()
            log.seek(max(0,end-1800))
            rec['output_tail']=log.read().decode('utf-8',errors='replace')
        if rec['status']=='passed':
            if key=='closed':
                saved=out/'software_receipt_checks_4f20805d.json'
                individual=json.loads(saved.read_bytes())
                if individual['manifest_sha256']!=CLOSED_PIN:
                    raise ValueError('Wrong closed manifest')
                inner=individual['checks']
                rec['inner_checks']={k:v['status'] for k,v in inner.items()}
                rec['closed_receipt_sha256']=digest(saved.read_bytes())
                if set(inner)!={'levels','partial','family','free_h060','free_h010'} or any(x['status']!='passed' for x in inner.values()):
                    rec['status']='failed_or_skipped_inner_checks'
            if key=='competitors':
                rec['numerical_comparison']=check_competitors(generated,root)
            if key=='feasible':
                raw=(tmp/key/'console').read_bytes()
                if len(raw)>32_768:
                    raise ValueError('Unexpected manufactured output size')
                smoke=json.loads(raw)
                if not (smoke['primary_energy_test_passed'] and smoke['lower_reference_rejected']
                        and smoke['t_intervals']==[4,8] and smoke['failed_pointwise_spatial_derivative_samples']==1
                        and math.isclose(smoke['spatial_derivative_point_max_relative'],1.,abs_tol=1e-13)
                        and smoke['maximum_normalized_integrated_derivative_defect']<=1e-14):
                    raise ValueError('Manufactured F90 energy and derivative checks disagree')
                rec['manufactured_F90_checks']=smoke
    except Exception as error:
        rec['status']='failed_validation_or_input'
        rec['error_type']=type(error).__name__
        rec['error']=str(error)[:900]
    finally:
        rec['elapsed_seconds']=round(time.monotonic()-start,4)
    return rec


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--list-inputs',action='store_true')
    p.add_argument('--repo-relative',action='store_true',help='print canonical paths from the repository root')
    p.add_argument('--out',type=Path)
    p.add_argument('--base',type=Path,default=BASE)
    a=p.parse_args()
    base=a.base.resolve()
    entries,checks=manifests(base)
    if a.list_inputs:
        files=sorted(set(entries)|{SUITE,CLOSED,'scripts/'+Path(__file__).name})
        if a.repo_relative:
            files=sorted((base/name).resolve().relative_to(base.parents[2]).as_posix() for name in files)
        print('\n'.join(files))
        return 0
    if a.out is None:
        p.error('--out is required for execution')
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    report=out/'software_suite_4f20805d.json'
    start=time.monotonic()
    doc=dict(schema='q151-matched-software-suite-receipt-v1',helper_sha256=digest(Path(__file__).read_bytes()),
             manifest_sha256=PIN,closed_manifest_sha256=CLOSED_PIN,wall_time_limit_seconds=CAP,
             workflow={k:os.environ.get(k) for k in ('GITHUB_RUN_ID','GITHUB_RUN_ATTEMPT','GITHUB_SHA','GITHUB_JOB')},
             status='running',checks={})
    write_receipt(report,doc)
    with tempfile.TemporaryDirectory(prefix='q151-suite-4f-') as td:
        for key in LABELS:
            item=execute(key,checks[key],base,entries,Path(td),out,CAP-(time.monotonic()-start))
            doc['checks'][key]=item
            write_receipt(report,doc)
    doc['elapsed_seconds']=round(time.monotonic()-start,4)
    doc['status']='passed' if all(x['status']=='passed' for x in doc['checks'].values()) else 'failed_or_incomplete'
    write_receipt(report,doc)
    print(doc['status'],{k:v['status'] for k,v in doc['checks'].items()},flush=True)
    return 0 if doc['status']=='passed' else 1


if __name__=='__main__':
    sys.exit(main())
