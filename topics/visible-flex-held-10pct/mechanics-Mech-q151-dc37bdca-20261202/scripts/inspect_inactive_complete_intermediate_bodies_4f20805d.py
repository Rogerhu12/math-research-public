"""Identify complete inactive run intermediates by Git object and exact-byte digest."""
import argparse
from hashlib import sha1, sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PATTERN=re.compile(r'results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[a-zA-Z0-9._-]+/output/(?:[a-zA-Z0-9._-]+/)*[a-zA-Z0-9._-]+\.json')
SKIP=('/states/','/reference_matrices/','/captured_pad_weights/','/natural_frame/',
      '/path_objects/','/release_source/','normalized_source_column_samples','common_material_angles')


def check(ok,why):
    if not ok:raise ValueError(why)


def git(*args):
    return subprocess.check_output(['git','-C',str(BASE),*args])


def run(a):
    raw=a.plan.read_bytes()
    p=json.loads(raw)
    head=git('rev-parse','HEAD').decode().strip()
    check(sha256(raw).hexdigest()==a.plan_sha256 and head==os.environ['GITHUB_SHA']
          and p['case']==os.environ['CASE'] and p['script']==[HERE.relative_to(BASE).as_posix(),
          sha256(HERE.read_bytes()).hexdigest()],'Different complete scan')
    active=set()
    candidates=[]
    files=git('ls-tree','-rz','HEAD','--','.').split(b'\0')
    for row in files:
        if not row:continue
        info,name=row.split(b'\t',1)
        mode,kind,oid=info.decode().split()
        rel=name.decode()
        path=BASE/rel
        if mode=='120000':
            active.add(path.resolve())
            continue
        if not (kind=='blob' and mode=='100644' and path.is_file() and not path.is_symlink()):
            continue
        size=path.stat().st_size
        if not 0<size<100000:continue
        if rel.endswith(('.md','.py','.mjs','.cjs')) or rel.startswith('parameters/'):
            body=path.read_bytes()
            for m in re.finditer(rb'(?:(?:\.\./)*|(?:\./)?)(results/runs/[a-zA-Z0-9_./-]+\.json)',body):
                active.add((BASE/m[1].decode()).resolve())
            if rel.endswith('.md'):
                for m in re.finditer(rb'\]\(([^#)\n]+\.json)(?:#.*?)?\)',body):
                    active.add((path.parent/os.fsdecode(m[1])).resolve())
        match=PATTERN.fullmatch(rel)
        if (match and int(match.group(1))<p['before_run'] and size>=p['minimum_bytes']
            and not any(x in rel for x in SKIP) and not any(x in path.name.lower() for x in p['protected'])):
            candidates.append((rel,size,oid))
    results=[]
    gross=0
    for rel,size,oid in sorted(candidates,key=lambda x:(-x[1],x[0])):
        path=BASE/rel
        if path.resolve() in active:continue
        raw=path.read_bytes()
        if sha1(b'blob %d\0'%size+raw).hexdigest()!=oid:continue
        if len(raw)!=size or b'\0' in raw or b'"restore_script"' in raw[:1600]:continue
        raw.decode('utf-8')
        results.append([rel,size,oid,sha256(raw).hexdigest()])
        gross+=size
        if gross>=p['gross_limit'] or len(results)>=p['max_items']:break
    output=dict(parent=head,count=len(results),total_bytes=gross,
                request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256],rows=results)
    body=(json.dumps(output,sort_keys=True,separators=(',',':'))+'\n').encode()
    check(len(body)<97000,'Unexpected catalogue size')
    a.out.mkdir(exist_ok=True,parents=True)
    (a.out/'inactive_intermediates_original_git_bodies.json').write_bytes(body)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--out',type=Path,required=True)
    run(parser.parse_args())
