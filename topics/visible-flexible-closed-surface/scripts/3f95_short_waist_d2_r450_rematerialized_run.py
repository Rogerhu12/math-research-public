"""Reproduce the actual R450 controls, emit its three meshes, and verify its next physical position."""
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
TAG='2aec58b4b9396700e2b197b8b6dcb8cee49ee435533c1430e243745feeb626cf'
BARE='586abe3c1900737ee99710eef73e1169b375c44beacce294430ae72cf3e6b832'

def frames(band,graph,out):
    C,M=Meshes.C,Meshes.M
    o=SimpleNamespace(patch=graph,band=band,expected_entity=TAG,expected=BARE,expected_band=R.BAND)
    xs,ys,_,identity=C.read_graph(o)
    ys=[[M.I(row.l,row.h) for row in chart] for chart in ys]
    original=M.C.P.packet(band,R.BAND)
    records=M.meshes(xs,ys,original,out,Meshes.projected,'R450','R450-cooriented-refinement')
    for record in records:
        checked=Meshes.I.verify(out/record['file'])
        if record['sha256']!=checked['sha256']:raise ValueError('mesh file changed')
        print(json.dumps(dict(stage='R450-actual-embedded-mesh',entity=identity,frame=record,integer=checked)),flush=True)
    (out/'frame-receipts.json').write_text(json.dumps(records,indent=2)+'\n')

def science(source,out,history):
    out.mkdir(parents=True,exist_ok=True)
    run=lambda name,*args: subprocess.run(['node','--max-old-space-size=7500',str(source/(name+'.cjs')),*map(str,args)],check=True)
    band=out/'band'
    run('3f95_r262_d2_portable_margin_prefix',band)
    run('3f95_short_waist_d2_r450_geometry_replay',band,out,history)
    field=out/'R450';mesh_error=None
    try:frames(band,field,out/'R450-frames')
    except (ValueError,TypeError,ArithmeticError,AssertionError) as exc:
        mesh_error=exc;print(json.dumps(dict(stage='R450-mesh-check-failed',reason=repr(exc))),flush=True)
    fit=out/'material-physical';fit.mkdir()
    (fit/'step-0').symlink_to(field,target_is_directory=True)
    run('3f95_short_waist_d2_r450_rematerialized_position',band,field,fit)
    hist=json.loads((fit/'actual-position-records.json').read_text())
    if hist[0]['entity']!=TAG or hist[0]['bare']!=BARE:raise ValueError('different parent')
    if len(hist)>1:
        meta=json.loads((fit/'step-1'/'graph.json').read_text())
        if meta['parent']!=TAG or hist[1]['accepted']!=1:raise ValueError('nonadjacent material-physical step')
        done=Prev.certify(source,out,fit,hist)
        print(json.dumps(dict(stage='R450-material-physical-terminal',accepted=1,complete=done,entity=hist[1]['entity'])),flush=True)
    else:print(json.dumps(dict(stage='R450-material-physical-terminal',accepted=0,entity=TAG)),flush=True)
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
            job.execute('R450-recorded-parent-mesh-and-real-positions',
                        [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                         '--out',str(job.directory/'outputs'),'--history-log',str(o.history_log)],report=False)
        finally:job.stop.set()
