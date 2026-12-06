"""Check retrieval of already registered public Git blobs without fetching donor trees."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import time


BASE = Path(__file__).resolve().parents[1]
PUBLIC_REPOSITORY = 'https://github.com/Rogerhu12/math-research-public.git'


def require(value, reason):
    if not value:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def command(root, args, data=None, seconds=180):
    started = time.monotonic()
    try:
        p = subprocess.run(['git','-C',str(root),*args],input=data,stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE,timeout=seconds)
        summary = dict(returncode=p.returncode,seconds=time.monotonic()-started,
                       stderr_bytes=len(p.stderr),stderr_sha256=sha(p.stderr))
        return p.stdout,summary
    except subprocess.TimeoutExpired as e:
        err=e.stderr or b''
        return b'',dict(returncode=None,timed_out=True,seconds=time.monotonic()-started,
                        stderr_bytes=len(err),stderr_sha256=sha(err))



def registered_catalog(spec):
    expected=spec['git_blob']
    reference=spec['source_commit']
    require(re.fullmatch(r'[a-f0-9]{40}',expected) is not None and
            re.fullmatch(r'[a-f0-9]{40}',reference) is not None,
            'Different immutable registry identity')
    local=BASE/spec['path']
    current=local.read_bytes() if local.is_file() else None
    audit=dict(expected_commit=reference,expected_git_blob=expected,
               current_bytes=None if current is None else len(current),
               current_git_blob=None if current is None else git_blob(current))
    if current is not None and len(current)==spec['bytes'] and git_blob(current)==expected:
        audit['selected']='matching_current_file'
        return current,audit
    raw,probe=command(BASE,['--no-lazy-fetch','cat-file','blob',expected])
    audit['local_immutable_object_probe']=probe
    if probe['returncode'] != 0:
        _,fetched=command(BASE,['fetch','--quiet','--no-tags','--no-write-fetch-head',
                               '--filter=blob:none','--depth=1','origin',reference])
        audit['immutable_registry_commit_fetch']=fetched
        require(fetched['returncode']==0,'Cannot obtain the original registered catalog commit')
        raw,loaded=command(BASE,['show',reference+':./'+spec['path']])
        audit['original_catalog_read']=loaded
        require(loaded['returncode']==0,'Cannot read the original registered catalog')
    require(len(raw)==spec['bytes'] and git_blob(raw)==expected,
            'Original registered catalog bytes differ')
    audit['selected']='exact_original_git_blob'
    return raw,audit


def inspect_objects(root, objects):
    query=('\n'.join(item['git_blob'] for item in objects)+'\n').encode()
    raw, status = command(root,['--no-lazy-fetch','cat-file',
        '--batch-check=%(objectname) %(objecttype) %(objectsize)'],query)
    if status['returncode'] != 0:
        return [],status
    lines = raw.decode('ascii').splitlines()
    require(len(lines)==len(objects),'Different original object response count')
    rows=[]
    for item,line in zip(objects,lines,strict=True):
        if line == item['git_blob']+' missing':
            rows.append(dict(git_blob=item['git_blob'],present=False))
        else:
            require(line==item['git_blob']+' blob '+str(item['bytes']),'Different registered object type or size')
            rows.append(dict(git_blob=item['git_blob'],present=True))
    return rows,status


def run(a,p):
    require(p['repository']==PUBLIC_REPOSITORY and 1<=p['maximum_objects']<=16,
            'Different public transport test')
    rec=p['registry']
    name=Path(rec['path'])
    require(not name.is_absolute() and '..' not in name.parts and
            str(name)=='results/source_receipts/archived_run_manifest_bodies_4f20805d.json',
            'Different registered source catalog')
    raw,catalog_recovery=registered_catalog(rec)
    require(len(raw)==rec['bytes'] and git_blob(raw)==rec['git_blob'],'Different original source registry')
    catalog=json.loads(raw)
    require(catalog['schema']=='q151-exact-git-manifest-recovery-v1' and
            catalog['owner_session']=='Mech-q151-4f20805d-20261202','Different original archive owner')
    chosen=[]; donors=set(); identifiers=set()
    for item in sorted(catalog['files'],key=lambda r:(r['source_commit'],r['path'])):
        if item['source_commit'] in donors or not 0<int(item['bytes'])<100000:
            continue
        require(re.fullmatch(r'results/runs/[0-9]+/[A-Za-z0-9_.-]+/run\.json',item['path']) is not None and
                re.fullmatch(r'[a-f0-9]{40}',item['source_commit']) is not None and
                re.fullmatch(r'[a-f0-9]{40}',item['git_blob']) is not None and
                re.fullmatch(r'[a-f0-9]{64}',item['sha256']) is not None,'Different original manifest identity')
        if item['git_blob'] in identifiers:
            continue
        chosen.append({key:item[key] for key in ('path','source_commit','bytes','git_blob','sha256')})
        donors.add(item['source_commit']);identifiers.add(item['git_blob'])
        if len(chosen)==p['maximum_objects']:
            break
    require(len(chosen)>=2,'Insufficient independent original donors')
    parent,status=inspect_objects(BASE,chosen)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        root=Path(folder)/'isolated-objects.git'
        created=subprocess.run(['git','init','--bare','--quiet',str(root)],
                               stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        _,remote=command(root,['remote','add','origin',PUBLIC_REPOSITORY])
        require(remote['returncode']==0,'Cannot create isolated public source remote')
        before,initial=inspect_objects(root,chosen)
        if initial['returncode'] != 0:
            result=dict(status='no_lazy_fetch_option_unavailable',parent_probe=status,isolated_probe=initial)
        else:
            require(not any(item['present'] for item in before),'The isolated source object store was not empty')
            _,transfer=command(root,['fetch','--quiet','--no-tags','--no-write-fetch-head',
                '--filter=blob:none','--depth=1','origin',*[item['git_blob'] for item in chosen]],
                seconds=p['transfer_timeout_seconds'])
            after,probe=inspect_objects(root,chosen)
            checked=[]
            if probe['returncode']==0:
                for item,found in zip(chosen,after,strict=True):
                    if not found['present']:
                        checked.append(dict(item,present=False,verified=False))
                        continue
                    body,loaded=command(root,['--no-lazy-fetch','cat-file','blob',item['git_blob']])
                    ok=(loaded['returncode']==0 and len(body)==item['bytes'] and
                        git_blob(body)==item['git_blob'] and sha(body)==item['sha256'])
                    require(ok,'Returned blob differs from its original bytes or signed identity')
                    checked.append(dict(item,present=True,verified=True,read_seconds=loaded['seconds']))
            success=transfer['returncode']==0 and len(checked)==len(chosen) and all(v['verified'] for v in checked)
            result=dict(status='exact_registered_blobs_retrieved' if success else 'original_donor_fallback_still_required',
                registry=dict(rec,sha256=sha(raw)),selected=len(chosen),parent_objects=parent,parent_probe=status,
                initial_isolated_probe=initial,transport=transfer,post_transport_probe=probe,objects=checked,
                all_selected_originals_verified=success)
    result.update(catalog_recovery=catalog_recovery,new_equilibria=0,new_integrations=0,existing_recovery_behavior_changed=False,
                  scope='This small isolated transport test does not establish throughput for the complete archive.')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'registered_git_blob_transport_probe.json').write_text(
        json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf8')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    raw=Path(a.registration).read_bytes()
    try:
        require(sha(raw)==a.sha256,'Different transport probe parameters')
        run(a,json.loads(raw))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        failure=dict(status='probe_did_not_complete',error_type=type(exc).__name__,
                     reason=str(exc) if isinstance(exc,ValueError) else 'Original probe command failed',
                     registration_sha256=sha(raw),existing_recovery_behavior_changed=False,
                     new_equilibria=0,new_integrations=0)
        (a.out/'registered_git_blob_transport_probe_failure.json').write_text(
            json.dumps(failure,indent=2,allow_nan=False)+'\n',encoding='utf8')
        raise
