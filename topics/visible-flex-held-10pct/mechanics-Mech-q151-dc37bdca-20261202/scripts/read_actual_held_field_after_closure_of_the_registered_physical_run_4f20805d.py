"""Resolve the exact numerical archive of a named physical job and run its original reader."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.request
import urllib.error

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
REPO='Rogerhu12/math-research-public'


def check(test,msg):
    if not test:
        raise ValueError(msg)


def signed(pair):
    name,digest=pair
    file=(BASE/name).resolve()
    check(file.is_relative_to(BASE) and file.stat().st_size<100000,'Invalid signed source')
    check(sha256(file.read_bytes()).hexdigest()==digest,'Changed input '+name)
    return file


def get(path):
    url='https://api.github.com/repos/'+REPO+'/actions/'+path
    req=urllib.request.Request(url,headers={'Authorization':'Bearer '+os.environ['HELD10_GH_TOKEN'],
                    'Accept':'application/vnd.github+json','User-Agent':'q151-actual-field-readback'})
    for pause in (2,5,10,20,40,60):
        try:
            with urllib.request.urlopen(req,timeout=45) as source:
                return json.load(source)
        except urllib.error.HTTPError as e:
            if e.code not in (403,429,500,502,503,504):raise
            if e.headers.get('X-RateLimit-Remaining')=='0':
                pause=max(pause,int(e.headers['X-RateLimit-Reset'])-time.time()+2.)
        except (TimeoutError,urllib.error.URLError):
            pass
        time.sleep(pause)
    raise RuntimeError('Cannot retrieve physical job identity')


def resolve(p,template):
    run,job,sha=p['execution']
    original=json.loads(signed(template['physical_job']).read_bytes())
    check(original['name']==p['source_case'] and original['args'][3]==
          (template.get('execution_plan') or template['physical_plan'])[1],
          'Different source run request')
    for delay in (60,90,120,180,240,300,360,420,480,540,600,600,600,600):
        physical=get('jobs/'+str(job))
        check(physical['id']==job and physical['run_id']==run and physical['head_sha']==sha
              and physical['name']==original['name'] and physical.get('run_attempt',1)==1,
              'Different physical job')
        if physical['status']=='completed':
            break
        time.sleep(delay)
    else:
        raise TimeoutError('Original simulation still running')
    steps={str(x['number']):x['conclusion'] for x in physical['steps'] if x['number'] in (7,10,11,12)}
    check(steps['7'] in ('failure','success') and steps['10']==steps['11']=='success' and
          steps['12'] in ('success','failure'),'Missing physical field or whole archive')
    target='q151-extension-%d-1-%s'%(run,original['name'])
    series=get('runs/%d/artifacts?per_page=100'%run)
    arc,=[f for f in series['artifacts'] if f['name']==target]
    check(not arc['expired'] and arc['workflow_run']['head_sha']==sha and
          re.fullmatch('sha256:[a-f0-9]{64}',arc['digest']) and arc['size_in_bytes']>0,
          'Invalid physical source')
    binding=dict(run_id=run,job_id=job,source_commit=sha,archive_id=arc['id'],archive_name=target,
                 archive_bytes=arc['size_in_bytes'],archive_sha256=arc['digest'][7:])
    template.update(archive=binding,expected_execution=p['execution'])
    if 'solver_step' in template:template['solver_step']=steps['7']
    if 'original_step_conclusions' in template:template['original_step_conclusions']=steps
    if 'reader_case' in template:template['reader_case']=p['case']
    if p.get('actual_reader'):template['entry']=p['actual_reader']
    return template


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(ref).read_bytes())
    check(p['schema']=='q151-read-held-field-after-original-archive-closure-v1'
          and signed(p['entry'])==HERE and p['case']==os.environ['CASE'] and
          os.environ['GITHUB_REPOSITORY']==REPO,'Unexpected numerical reader')
    task=json.loads((BASE/'parameters'/os.environ['REQUEST']).read_bytes())
    expected=dict(name=p['case'],script=HERE.name,args=['--plan','{task}/'+ref[0],
        '--plan-sha256',ref[1],'--grid-dir','{grid}','--out','{out}'])
    check([j for j in task['jobs'] if j['name']==p['case']]==[expected],'Unregistered readback')
    q=resolve(p,json.loads(signed(p['reader_template']).read_bytes()))
    source=signed(q['entry'])
    a.out.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(q,indent=2,ensure_ascii=False)+'\n').encode()
    binding='held_material_readback_inputs.json'
    (a.out/binding).write_bytes(data)
    receipt=BASE/'results/runs'/os.environ['GITHUB_RUN_ID']/(
        'extension-'+os.environ['GITHUB_RUN_ATTEMPT']+'-'+p['case'])/'output'/binding
    check(receipt.resolve().is_relative_to(BASE/'results/runs') and
          (not receipt.exists() or receipt.read_bytes()==data),'Wrong scientific input destination')
    receipt.parent.mkdir(parents=True,exist_ok=True)
    receipt.write_bytes(data)
    subprocess.run([sys.executable,str(source),'--plan',str(receipt),'--plan-sha256',sha256(data).hexdigest(),
                    '--grid-dir',str(a.grid_dir),'--out',str(a.out)],check=True,cwd=BASE)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
