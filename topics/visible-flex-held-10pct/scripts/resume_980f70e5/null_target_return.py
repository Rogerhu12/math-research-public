"""Verify and return both signed rim-nullspace designs to the original fixed-H/g annulus and shoulder."""
import argparse
from datetime import datetime,timezone
import json
import os
from pathlib import Path
import signal
import subprocess
import sys

HERE=Path(__file__).resolve().parent
SCRIPTS=Path(os.environ.get('HELD10_TOPIC_SCRIPTS',HERE.parent))
sys.path.insert(0,str(SCRIPTS/'resume_a1252693/twofold'))
from e459_feedback import current_field,digest,read,write
from fresh_return_pipeline import TARGET, stage_paths, verify_files

CASES = {'keep': {'target': '40cb7457425512d435829f8e822e2bada07c0ccd9a74256e14f4702326a39d19', 'design': '14a43506380fda0c93fa21fa3faa307e92f591d760ecb11480f7dcf5ae9303b7'}, 'floor2990': {'target': 'b9206324873f7c15cae4774ba8e3911e709832b9d55484cbe227d6cb63322b4b', 'design': '488d6ea4987cedaf98c4ead42e9ebed66dc80f604f6093ecee46682d456f26e0'}}


def check_rules(out):
    repo=Path(os.environ['RUNNER_TEMP'])/'rules'
    git=['git','-C',str(repo)]
    subprocess.run([*git,'pull','--rebase','origin','main'],check=True)
    files=('README.md',os.environ['TOPIC']+'/README.md')
    subprocess.run([*git,'diff','--exit-code',os.environ['RULES_READ'],'HEAD','--',*files],check=True)
    head=subprocess.check_output([*git,'rev-parse','HEAD'],text=True).strip()
    rec=dict(head=head,utc=datetime.now(timezone.utc).isoformat(),rules={name:digest(repo/name) for name in files})
    with (out/'rules-read-heads.txt').open('a') as f:f.write(json.dumps(rec)+'\n')


def launch(out,tool,argv,watch):
    command=[sys.executable,'-u',str(tool),*map(str,argv)]
    with (out/'null-return-commands.jsonl').open('a') as fp:
        fp.write(json.dumps(dict(command=command,source=digest(tool)))+'\n')
    if watch:check_rules(out)
    child=subprocess.Popen(command,start_new_session=True)
    try:
        while True:
            try:
                code=child.wait(timeout=1500);break
            except subprocess.TimeoutExpired:
                if watch:check_rules(out)
    finally:
        if child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL);child.wait()
    if watch:check_rules(out)
    if code:raise subprocess.CalledProcessError(code,command)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('work','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--inputs',type=Path,default=HERE/'parameters')
    p.add_argument('--case',choices=CASES,required=True);p.add_argument('--watch-rules',action='store_true')
    p.add_argument('--phase',choices=('check','ring','shoulder','archive'),required=True)
    p.add_argument('--checkpoint',choices=('ring','shoulder'))
    a=p.parse_args();work=a.work.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    std=SCRIPTS/'resume_980f70e5';parent=std/'parameters/cloud-two-direction-target.json'
    current=a.inputs/('cloud-null-'+a.case+'-target.json');design=a.inputs/('cloud-null-'+a.case+'-design.json')
    expected=CASES[a.case];assert digest(current)==expected['target'] and digest(design)==expected['design'] and digest(parent)==TARGET
    if a.phase=='archive':
        if a.checkpoint not in ('ring','shoulder'):p.error('Specify the saved stage')
        names=(*stage_paths(a.checkpoint),'verified.json','null-return-commands.jsonl')
        names=[n for n in names if (out/n).exists()]
        report=out/('checkpoint-'+a.checkpoint+'.json')
        small={}
        for name in names:
            f=out/name
            for z in ([f] if f.is_file() else f.rglob('*.json')):
                if z.is_file() and z.stat().st_size<100000:small[str(z.relative_to(out))]=digest(z)
        write(report,dict(case=a.case,phase=a.checkpoint,target=expected['target'],design=expected['design'],parent=TARGET,
            parent_center_artifact='15589554169',reference_artifact='15490943896',original_root=str(out),
            created_utc=datetime.now(timezone.utc).isoformat(),included=names,small_receipts=small))
        tar=out/('checkpoint-'+a.checkpoint+'.tgz')
        subprocess.run(['tar','-I','gzip -1','-cf',str(tar),'-C',str(out),*names,report.name],check=True)
        print('ORIGINAL_NULL_CHECKPOINT',a.case,a.checkpoint,digest(tar),flush=True);return
    center=work/'center';verify_files(center,work,parent)
    if a.phase=='check':
        launch(out,HERE/'verify_null_target.py',['--center',center,'--parent',parent,'--target',current,
            '--design',design,'--out',out/'verified.json'],a.watch_rules)
        return
    verified=read(out/'verified.json');assert verified['target']==expected['target'] and verified['design']==expected['design']
    launch(out,std/'fresh_joint_return.py',['--center',center,'--work',work,'--target',current,
        '--out',out,'--phase',a.phase,'--line-search','two-scaled'],a.watch_rules)
    row,field,geom=current_field(out/'annulus',current)
    record=dict(phase=a.phase,case=a.case,target=digest(current),field=digest(field),metric=row['metric'],
                geometry=digest(geom),utc=datetime.now(timezone.utc).isoformat(),verified_prediction=digest(out/'verified.json'))
    if a.phase=='shoulder':
        actual=read(out/'measured.json');assert actual['field']==record['field'] and actual['metric']==record['metric'] and actual['target']==record['target']
        record['measured']=digest(out/'measured.json')
    with (out/'stages.jsonl').open('a') as fp:fp.write(json.dumps(record)+'\n')
    print('ORIGINAL_NULL_STAGE',record,flush=True)

if __name__=='__main__':main()
