"""Rebuild R445 once, check its ASCII facets, and advance its cooriented position family."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import threading
from types import SimpleNamespace

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

M=load('3f95_short_waist_d2_prefix_meshes')
R=M.Parent
EXPECTED_FRAMES=[
    '7d50a5cd4abd99986c87eb3c3de206d2cce3664d7c44ec2fcf2bac65a27ca104',
    '405eae70646bc00301f9e935cd5f0e95d199886b045edf5ec5a45948cbdcfbb5',
    '91129d834a53ae353cb79a91818e223b813ea1bf844f48490c0e663284c73e1d']

def science(source,out):
    out.mkdir(exist_ok=True,parents=True)
    band=out/'band';patch=out/'child'
    subprocess.run(['node',str(source/'3f95_r262_d2_portable_margin_prefix.cjs'),str(band)],check=True)
    subprocess.run(['node','--max-old-space-size=5000',str(source/'3f95_short_waist_d2_prefix_finite_ancestors.cjs'),
                    str(band),str(out)],check=True)
    opts=SimpleNamespace(patch=patch,band=band,expected=M.CHILD,expected_band=R.BAND)
    xs,ys,_=M.C.read(opts)
    frames=M.meshes(xs,ys,M.C.P.packet(band,R.BAND),out/'meshes')
    if [f['sha256'] for f in frames]!=EXPECTED_FRAMES:
        raise ValueError('three actual old meshes have different bytes')
    verifier=load('3f95_short_waist_mesh_embedding')
    errors=[]
    for frame in frames:
        try:
            stats=verifier.verify(out/'meshes'/frame['file'])
            if stats['sha256']!=frame['sha256']:raise ArithmeticError('integer facet report identity')
            print(json.dumps(dict(stage='R445-exact-ASCII-facets',verified=stats)),flush=True)
        except (ArithmeticError,RuntimeError,ValueError,AssertionError) as exc:
            errors.append([frame['sha256'],repr(exc)])
            print(json.dumps(dict(stage='R445-exact-ASCII-facets-failure',field=M.CHILD,mesh=frame['sha256'],detail=repr(exc))),flush=True)
    fit=out/'positions';fit.mkdir(exist_ok=True)
    subprocess.run(['node','--max-old-space-size=6500',str(source/'3f95_short_waist_d2_finite_cooriented_positions.cjs'),
                    str(band),str(patch),str(fit),'8'],check=True)
    hist=json.loads((fit/'actual-position-records.json').read_text())
    for item in hist:
        j=item['accepted'];d=fit/f'step-{j}'
        for name,key in [('pva.f64le','bare'),('graph.json','entity'),('delta.f64le','delta')]:
            if hashlib.sha256((d/name).read_bytes()).hexdigest()!=item[key]:raise ValueError('final output identity')
    print(json.dumps(dict(stage='complete-cooriented-position-proof-input',parent=M.CHILD,
                          selected=hist[-1],accepted=len(hist)-1,mesh_failures=errors)),flush=True)
    if errors:raise ArithmeticError('old mesh integer embedding failure, see exact field report above')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    if o.science is not None:science(o.science,o.out)
    else:
        job=R.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('recover-R445-and-advance-finite-cooriented-position',
                        [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                         '--out',str(job.directory/'outputs')],report=False)
        finally:job.stop.set()
