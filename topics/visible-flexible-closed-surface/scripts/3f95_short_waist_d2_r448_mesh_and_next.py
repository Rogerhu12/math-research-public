"""Emit R448 meshes and advance the same position in the wider physical basis."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import threading

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

Prior=load('3f95_short_waist_d2_finite_cooriented_run')
Meshes=load('3f95_short_waist_d2_r448_meshes')
R=Prior.R

def science(source,out):
    out.mkdir(exist_ok=True,parents=True);band=out/'band';node=['node','--max-old-space-size=7000']
    def script(name,*args):
        subprocess.run(node+[str(source/(name+'.cjs')),*map(str,args)],check=True)
    script('3f95_r262_d2_portable_margin_prefix',band)
    script('3f95_short_waist_d2_prefix_finite_ancestors',band,out)
    fit=out/'r448-positions';fit.mkdir()
    script('3f95_short_waist_d2_finite_cooriented_positions',band,out/'child',fit,8)
    actual=fit/'step-8';old=json.loads((fit/'actual-position-records.json').read_text())[-1]
    if old['entity']!=Meshes.TAG or old['bare']!=Meshes.BARE:raise ArithmeticError('different physical prefix')
    mesh_error=None
    try:
        Meshes.emit(band,actual,out/'r448-frames')
    except (ArithmeticError,ValueError,AssertionError,TypeError) as exc:
        mesh_error=exc;print(json.dumps(dict(stage='R448-mesh-check-failed',reason=repr(exc))),flush=True)
    nxt=out/'new-position';nxt.mkdir();(nxt/'step-0').symlink_to(actual,target_is_directory=True)
    script('3f95_short_waist_d2_r448_next_positions',band,actual,nxt)
    hist=json.loads((nxt/'actual-position-records.json').read_text())
    if hist[0]['entity']!=Meshes.TAG:raise ValueError('wrong starting graph')
    if len(hist)>1:
        for row in hist[1:]:
            h=json.loads((nxt/f"step-{row['accepted']}"/'graph.json').read_text())
            if h['parent']!=Meshes.TAG:raise ValueError('different physical base')
        done=Prior.certify(source,out,nxt,hist)
        print(json.dumps(dict(stage='actual-expanded-terminal',accepted=len(hist)-1,complete=done,field=hist[-1]['entity'])),flush=True)
    else:print(json.dumps(dict(stage='actual-expanded-terminal',accepted=0,field=Meshes.TAG)),flush=True)
    if mesh_error is not None:raise mesh_error

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--out',required=True,type=Path);o=p.parse_args()
    if o.science is not None:science(o.science,o.out)
    else:
        job=R.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('R448-actual-meshes-and-next-field',
                [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                 '--out',str(job.directory/'outputs')],report=False)
        finally:job.stop.set()
