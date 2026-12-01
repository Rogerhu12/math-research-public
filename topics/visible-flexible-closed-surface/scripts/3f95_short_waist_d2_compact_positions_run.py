"""Fit compact Cartesian controls across the three complementary charts of the R450 third position."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import threading
from types import SimpleNamespace

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

Prev=load('3f95_short_waist_d2_finite_cooriented_run')
R=Prev.R
Meshes=load('3f95_short_waist_d2_r448_meshes')
TAG='fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20'
BARE='6ddece17fbc54c3f680b30fcf1cd06e01da144667d551a18f8d105e4faf819c0'

def frames(band,graph,out):
    C,M=Meshes.C,Meshes.M
    o=SimpleNamespace(patch=graph,band=band,expected_entity=TAG,expected=BARE,expected_band=R.BAND)
    xs,ys,_,identity=C.read_graph(o)
    ys=[[M.I(row.l,row.h) for row in chart] for chart in ys]
    original=M.C.P.packet(band,R.BAND)
    records=M.meshes(xs,ys,original,out,Meshes.projected,'R450-third','R450-third-cooriented-position')
    for record in records:
        checked=Meshes.I.verify(out/record['file'])
        if record['sha256']!=checked['sha256']:raise ValueError('mesh file changed')
        print(json.dumps(dict(stage='R450-third-actual-embedded-mesh',entity=identity,frame=record,integer=checked)),flush=True)
    (out/'frame-receipts.json').write_text(json.dumps(records,indent=2)+'\n')

def science(source,out,history):
    out.mkdir(parents=True,exist_ok=True)
    run=lambda name,*args: subprocess.run(['node','--max-old-space-size=7500',str(source/(name+'.cjs')),*map(str,args)],check=True)
    band=out/'band'
    run('3f95_r262_d2_portable_margin_prefix',band)
    run('3f95_short_waist_d2_r450_geometry_replay',band,out,history)
    run('3f95_short_waist_d2_third_closed_replay',band,out/'R450',out/'third-field')
    field=out/'third-field';mesh_error=None
    try:frames(band,field,out/'third-frames')
    except (ValueError,TypeError,ArithmeticError,AssertionError) as exc:
        mesh_error=exc;print(json.dumps(dict(stage='R450-mesh-check-failed',reason=repr(exc))),flush=True)
    fit=out/'compact-physical';fit.mkdir()
    (fit/'step-0').symlink_to(field,target_is_directory=True)
    subprocess.run([sys.executable,'-u',str(source/'3f95_short_waist_d2_compact_wall_positions.py'),str(field),str(band),str(fit),'--steps','6'],check=True)
    hist=json.loads((fit/'actual-position-records.json').read_text())
    if hist[0]['entity']!=TAG or hist[0]['bare']!=BARE:raise ValueError('different parent')
    if len(hist)>1:
        for i,rec in enumerate(hist[1:],1):
            meta=json.loads((fit/f'step-{i}'/'graph.json').read_text())
            if meta['parent']!=TAG or rec['accepted']!=i:raise ValueError('incorrect compact position stage')
        done=Prev.certify(source,out,fit,hist)
        print(json.dumps(dict(stage='compact-R395-terminal',accepted=len(hist)-1,complete=done,entity=hist[-1]['entity'])),flush=True)
    else:print(json.dumps(dict(stage='compact-R395-terminal',accepted=0,entity=TAG)),flush=True)
    if mesh_error is not None:raise mesh_error

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--history-log',type=Path,required=True);p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    if o.science is not None:science(o.science,o.out,o.history_log)
    else:
        job=R.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('R450-third-parent-mesh-and-whole-complement-positions',
                        [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                         '--out',str(job.directory/'outputs'),'--history-log',str(o.history_log)],report=False)
        finally:job.stop.set()
