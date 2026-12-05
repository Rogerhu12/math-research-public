"""Collect the exact sparse input files of the continuous spindle movie and audit a few retained shape evaluations."""
import sys,json,time,hashlib,shutil
from pathlib import Path
import numpy as np
from r939_evaluate_the_closed_spectral_spindle_shape_layers_at_any_time_using_true_polar_clearances_and_both_material_derivatives import Movie

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);start=time.perf_counter();rec=[]
    def emit(kind,**fields):
        row=dict(kind=kind,seconds=time.perf_counter()-start,**fields);rec.append(row)
        (out/'summary.json').write_text(json.dumps(rec,allow_nan=False))
        print('REGISTERED_SPINDLE_TRANSFER',kind,json.dumps(row,allow_nan=False),flush=True)
    materials={};sources=[]
    for group in cfg['restore']:
        for meta in group['files']:
            name=meta.get('destination',meta['name'])
            if name in materials:raise ValueError(('Repeated destination',name))
            p=src/name
            with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
            meta=dict(name=name,bytes=p.stat().st_size,sha256=sha)
            if name.startswith('closed-shape-world-'):
                sources.append(meta);emit('full_true_source',**meta)
            else:
                shutil.copyfile(p,out/name);materials[name]=meta
    (out/'all-physical-and-material-definition-members.json').write_text(json.dumps(list(materials.values())))
    movie=Movie(cfg,src);worst=0.
    for j in (4,7,8):
        t=cfg['shared_read']['times'][j]
        for k in (0,1):
            name=f'closed-shape-world-{j}-{k}.npz'
            with np.load(src/name) as z:
                # Include the actual extremal curvature and one independent current material ray from this saved layout.
                ids=np.unique([3, len(z['x'])//3, int(abs(z['K']).max(axis=1).argmax()),len(z['x'])-3])
                F=movie.eval(t,z['x'][ids],z['u'][ids],True);T=F['T'];H=F['acc']
                W=np.stack((F['X'],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]))
                error=np.max(abs(W-z['W'][:,ids]),axis=(1,2));normal=float(abs(F['N']-z['N'][ids]).max())
                worst=max(worst,error.max(),normal)
                emit('actual_replay',j=j,k=k,points=len(ids),six_component_differences=error.tolist(),normal=normal)
    emit('complete',members=len(materials),joined_shape=len(cfg['joined_shape_definitions']),
         closed_shape=len(cfg['closed_shape_definitions']),largest_difference=float(worst),old_model_or_solver_calls=0)
    if worst>2e-7:raise ArithmeticError('One of the six Cartesian derivatives differed from the retained field')

if __name__=='__main__':main()
