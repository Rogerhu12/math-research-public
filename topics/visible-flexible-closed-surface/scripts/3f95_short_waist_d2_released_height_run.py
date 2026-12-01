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

def science(source,out,history,bind_new=False):
    out.mkdir(parents=True,exist_ok=True)
    run=lambda name,*args: subprocess.run(['node','--max-old-space-size=7500',str(source/(name+'.cjs')),*map(str,args)],check=True)
    band=out/'band'
    run('3f95_r262_d2_portable_margin_prefix',band)
    run('3f95_short_waist_d2_r450_geometry_replay',band,out,history)
    run('3f95_short_waist_d2_third_closed_replay',band,out/'R450',out/'third-field')
    field=out/'third-field'
    # Recompute only the one selected direction of the fourth field.
    # The legacy module's own bytes are part of its stored field identity.
    module=load('3f95_short_waist_d2_frozen_compact_wall')
    F=module.Waist(field,band,6,8);A=module.Grid(F,44,84,.383,.271)
    c=module.np.zeros((F.nb,F.nc));before=A.gram(c)
    step=.006*A.step(c,before['gram'],30,3e-5)
    fourth=out/'fourth-field';receipt=module.write_field(F,step,fourth)
    tag='a94b2b9fca2f7e8409d54c2e3cd77dc820456bc8670d976e3bb62fd89ef02924'
    bare='88e7e58239c76bc8ca8414a163f5272943073126fb7632cae43b296f8c6902b8'
    delta='f40e405ffe15108128bf7b50ee096517817fbf0b776b93f7bda0541696e24aa9'
    same=receipt==dict(entity=tag,bare=bare,delta=delta)
    if not same and not bind_new:
        raise ValueError(('fourth field did not replay',receipt))
    if not same:
        tag,bare,delta=(receipt[key] for key in ('entity','bare','delta'))
        meta=json.loads((fourth/'graph.json').read_text())
        if (meta['parent']!=TAG or meta['retained']!=R.BAND or meta['underlying_table']!=bare
            or meta['position_increment']!=delta or F.graph!=field):
            raise ValueError('new direction has no verified actual third-field ancestry')
    print(json.dumps(dict(stage='actual-fourth-waist-binding',same_as_R450_fourth=same,parent=TAG,
                          direction=[30,3e-5,.006],**receipt)),flush=True)
    del A,F,c,step
    fit=out/'released-physical';fit.mkdir()
    (fit/'step-0').symlink_to(fourth,target_is_directory=True)
    subprocess.run([sys.executable,'-u',str(source/'3f95_short_waist_d2_compact_wall_positions.py'),str(fourth),
                    str(band),str(fit),'--steps','8','--release-height','--group','4','--mode','10',
                    '--expected-entity',tag,'--expected-bare',bare],check=True)
    hist=json.loads((fit/'actual-position-records.json').read_text())
    if hist[0]!=dict(accepted=0,**receipt):raise ValueError('different physical parent')
    for i,entry in enumerate(hist[1:],1):
        directory=fit/f'step-{i}'
        meta=json.loads((directory/'graph.json').read_text())
        z=directory/'post_height.f64le'
        values=module.np.fromfile(z,dtype='<f8')
        if meta['parent']!=tag or entry['accepted']!=i or meta['released_height']!=module.dg(z.read_bytes()):
            raise ValueError('incorrect vertical field identity')
        hmax=float(module.np.max(abs(values.reshape(179,3,41)[65:114,0])))
        if not hmax>0:raise ValueError('the new flat physical height vanished')
        print(json.dumps(dict(stage='actual-independent-flat-height',entity=entry['entity'],height=meta['released_height'],
                              flat_maximum_absolute_value_coefficient=hmax)),flush=True)
    if len(hist)>1:
        done=Prev.certify(source,out,fit,hist)
        end=hist[-1]
        print(json.dumps(dict(stage='released-height-terminal',complete=done,**end)),flush=True)
    else:print(json.dumps(dict(stage='released-height-terminal',**hist[0])),flush=True)
    # Emit and independently reparse the fourth position's meshes even on a zero step.
    C,M=Meshes.C,Meshes.M
    xs,ys,_,_=C.read_graph(SimpleNamespace(patch=fourth,band=band,expected_entity=tag,expected=bare,expected_band=R.BAND))
    ys=[[M.I(row.l,row.h) for row in chart] for chart in ys]
    meshdir=out/'fourth-frames'
    name='R450-fourth' if same else 'independent-'+tag[:12]
    records=M.meshes(xs,ys,C.old.P.packet(band,R.BAND),meshdir,Meshes.projected,name,name+'-position')
    for frame in records:
        proof=Meshes.I.verify(meshdir/frame['file'])
        if frame['sha256']!=proof['sha256']:raise ValueError('mesh changed during reparse')
        print(json.dumps(dict(stage='fourth-actual-integer-mesh',entity=tag,frame=frame,integer=proof)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--bind-new',action='store_true');p.add_argument('--history-log',type=Path,required=True);p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    if o.science is not None:science(o.science,o.out,o.history_log,o.bind_new)
    else:
        job=R.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('R450-fourth-independent-physical-heights',
                        [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                         '--out',str(job.directory/'outputs'),'--history-log',str(o.history_log)]+(['--bind-new'] if o.bind_new else []),report=False)
        finally:job.stop.set()
