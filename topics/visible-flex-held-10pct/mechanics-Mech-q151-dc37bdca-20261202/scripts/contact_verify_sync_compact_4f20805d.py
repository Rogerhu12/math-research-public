"""Run both signed contact verification jobs sequentially with independent stage receipts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


COMPACT={
    'parameters/contact_compact_backend_check_4f20805d.json':'66184a55b23ddfea1d72c21d112c31c8e199792ac40a68bf882bb34a0f288bf5',
    'scripts/contact_compact_backend_4f20805d.py':'4403dfbf903ee39d8c834662dc9e526a8b8b498329137be48eadb6f75fa75d46',
    'scripts/contact_compact_backend_check_4f20805d.py':'9356fb2427da30203cefb8cbffb5bd1b593eed56ec59f09f008c7eff7c052dbc',
    'scripts/contact_compact_mapped_4f20805d.py':'cb44fb61a3f51279b863a43f0a999b1a83166c5bfdd86d7ea7a2eb6d6c0b6ed8',
}
SYNC={
    'scripts/contact_fixed_sync_binary_reaudit_4f20805d.py':'7837bd5182972a757383466001f7b327ae259f6087f20687e1c2b9a12f7110d3',
    'parameters/contact_fixed_free_sync_completed_4f20805d.json':'abb9284bcf3e62a9bc810ba40132c7beab14240b99ddb1ee09acc9ae9ee9fc47',
}


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def save(path,record):
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False,suffix='.tmp') as f:
        tmp=Path(f.name)
        json.dump(record,f,indent=2,allow_nan=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp,path)


def observe(path):
    if not path.is_file():
        return None
    st=path.stat()
    return dict(sha256=sha(path),bytes=st.st_size,mtime_ns=st.st_mtime_ns,inode=st.st_ino)


def stage(a,name,summary,receipt):
    started=time.monotonic()
    work=a.out/name
    if name=='sync-binary':
        pinned=SYNC
        result=work/'contact_fixed_sync_binary_reaudit_4f20805d.json'
    else:
        pinned=COMPACT
        result=work/'compact-equivalence.json'
    row=dict(name=name,status='validating_inputs',passed=False,argv=None,returncode=None,
             source_sha256={},expected_result=str(result.relative_to(a.out)))
    summary['stages'].append(row)
    save(receipt,summary)
    before=None
    try:
        work.mkdir(parents=True,exist_ok=True)
        before=observe(result)
        for relative,expected in pinned.items():
            actual=sha(a.base/relative)
            row['source_sha256'][relative]=actual
            if actual!=expected:
                raise ValueError('Frozen input SHA differs: '+relative)
        if name=='sync-binary':
            script='contact_fixed_sync_binary_reaudit_4f20805d.py'
            args=['--out',str(work)]
        else:
            plan=json.loads((a.base/'parameters/contact_compact_backend_check_4f20805d.json').read_bytes())
            job,=plan['jobs']
            script=job['script']
            # Preserve the signed child argv exactly apart from its three
            # documented substitutions. Compact caches stay in the grid dir.
            mapping={'{cache}':str(a.cache),'{grid}':str(a.grid_dir),'{out}':str(work)}
            args=[]
            for token in job['args']:
                for marker,value in mapping.items():
                    token=token.replace(marker,value)
                args.append(token)
        cmd=[sys.executable,str(a.base/'scripts'/script),*args]
        row.update(status='running',argv=cmd)
        save(receipt,summary)
        proc=subprocess.run(cmd,cwd=a.base,check=False)
        row['returncode']=proc.returncode
        after=observe(result)
        if after is not None and after!=before:
            row['observed_result']=after
            report=json.loads(result.read_bytes())
            success=(report.get('independently_read_new_sync_npz') is True if name=='sync-binary' else
                     report.get('stage')=='complete' and report.get('passes_equivalence_checks') is True)
            row['child_result_pass']=bool(success)
        else:
            row['child_result_pass']=False
        row['passed']=bool(proc.returncode==0 and row['child_result_pass'])
        row['status']='passed' if row['passed'] else 'failed'
    except (OSError,ValueError,KeyError,TypeError) as exc:
        row.update(status='failed',error_type=type(exc).__name__,error=str(exc))
        after=observe(result) if result.is_file() else None
        if after is not None and after!=before:
            row['observed_result']=after
    finally:
        row['elapsed_seconds']=time.monotonic()-started
        save(receipt,summary)
    return row['passed']


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    for key in ('base','cache','grid_dir','out'):
        setattr(a,key,getattr(a,key).resolve())
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    receipt=a.out/'contact_verification_stages_4f20805d.json'
    summary=dict(schema='q151-independent-contact-verifications-v1',source_sha256=sha(Path(__file__)),
                 stage_order=['sync-binary','compact'],stages=[],complete=False,all_passed=False)
    start=time.monotonic()
    # Materialize both outcomes before aggregating so a failed first case
    # never short-circuits the independent compact-equivalence case.
    success=[stage(a,name,summary,receipt) for name in summary['stage_order']]
    summary.update(complete=True,all_passed=all(success),elapsed_seconds=time.monotonic()-start,
                   equilibrium_solves=0)
    save(receipt,summary)
    return 0 if summary['all_passed'] else 1


if __name__=='__main__':
    sys.exit(main())
