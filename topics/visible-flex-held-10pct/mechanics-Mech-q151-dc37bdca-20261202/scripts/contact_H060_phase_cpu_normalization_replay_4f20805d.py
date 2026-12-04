"""Rebuild #108's 16×128 grid and phase triangular normalization under its AVX2 CPU dispatch."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','work','frame','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--stage',type=int,help=argparse.SUPPRESS)
    a=p.parse_args()
    a.work.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    dispatch={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
    if a.stage is None:
        env=os.environ.copy();env.update(dispatch)
        for stage in range(-1,12):
            subprocess.run([sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--stage',str(stage)],env=env,check=True)
        return
    if not all(os.environ.get(k)==v for k,v in dispatch.items()):
        raise ValueError('Run the parent entry to set numerical dispatch before loading NumPy')
    import numpy as np
    import scipy
    from threadpoolctl import threadpool_info
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,raw,digest
    from contact_resume_4f20805d import freeze
    from contact_common_phase_carrier_fields_4f20805d import TiledGeometry
    from contact_F15_append_direct_midphases_4f20805d import native_delta
    tic=time.monotonic()
    owner=json.loads(a.frame.read_bytes())['owner']
    mf=BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']
    manifest=json.loads(mf.read_bytes())
    name=lambda i:a.work/(f'normalized-{i:02d}.npy')
    with tempfile.TemporaryDirectory() as td:
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import Grid
        if a.stage==-1:
            old=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir)
            cols=old.basis.extra
            if len(cols)!=15 or old.size!=4119:raise ValueError('Different original chart')
            grid={k:{'expected':v,'actual':raw(getattr(old.grid,k))} for k,v in owner['grid'].items()}
            if any(d['expected']!=d['actual'] for d in grid.values()):raise ValueError('Native grid does not reproduce the phase owner')
            unit=old.weights/old.area;np.save(a.work/'normalized_weights.npy',unit)
            out={'owner_source_sha256':digest(a.frame),'model_manifest_sha256':digest(mf),'script_sha256':digest(__file__),'native_grid':grid,'old_chart_labels':list(old.enrichment),'normalized_fields_sha256':[],'unit_weights_sha256':raw(unit),'environment':dispatch,'numpy':np.__version__,'scipy':scipy.__version__,'threadpool_runtime':[{'architecture':q.get('architecture'),'version':q.get('version'),'num_threads':q.get('num_threads')} for q in threadpool_info()],'columns':{},'stages':[],'physical_solves':0,'scope':'Only five native grid arrays and twelve direct-phase triangular coefficient arrays are compared with the original phase owner.'}
            for i,col in enumerate(cols):
                np.save(name(i),col);out['normalized_fields_sha256'].append(raw(col))
        else:
            out=json.loads(a.out.read_bytes());i=a.stage
            if out['owner_source_sha256']!=digest(a.frame) or out['script_sha256']!=digest(__file__) or len(out['columns'])!=i:raise ValueError('Different or incomplete predecessor')
            weight=np.load(a.work/'normalized_weights.npy',mmap_mode='r')
            if raw(weight)!=out['unit_weights_sha256']:raise ValueError('Different normalized area')
            prior=[np.load(name(j),mmap_mode='r') for j in range(15+i)]
            if [raw(c) for c in prior]!=out['normalized_fields_sha256']:raise ValueError('Different preceding native field')
            shell=SimpleNamespace(grid=Grid(a.grid_dir,16,128,ss=2),scale=1.)
            src=TiledGeometry(Q151Geometry.from_cache(a.cache))
            deg=7.5+15*i;label='phase_'+format(deg,'g')
            v=native_delta(shell,src,deg)
            def inner(x,y):
                return sum(np.einsum('ruc,ruc,ru->',p,q,weight) for p,q in zip(x,y))
            initial=float(np.sqrt(inner(v,v)));co=np.zeros(len(prior))
            for _ in range(2):
                for j,col in enumerate(prior):
                    proj=inner(v,col);co[j]+=proj;v-=proj*col
            norm=float(np.sqrt(inner(v,v)))
            if not norm>1.e-11*max(1.,initial):raise ValueError('Source is not independently resolved')
            col=v/norm;np.save(name(15+i),col);out['normalized_fields_sha256'].append(raw(col))
            h=raw(np.r_[co,norm]);out['columns'][label]={'expected':owner['coefficients'][label],'actual':h,'equal':h==owner['coefficients'][label],'direct_norm':initial,'orthogonal_norm':norm}
            if i==11:out['all_twelve_equal']=all(q['equal'] for q in out['columns'].values())
        out['stages'].append({'stage':a.stage,'seconds':time.monotonic()-tic,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');os.replace(tmp,a.out)
        print(a.stage,out['stages'][-1],flush=True)
if __name__=='__main__':
    main()
