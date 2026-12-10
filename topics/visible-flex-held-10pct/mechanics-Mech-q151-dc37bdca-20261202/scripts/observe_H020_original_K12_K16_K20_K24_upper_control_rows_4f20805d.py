"""Probe the six historical H020 control rows without solving a field.

Only compare the literal H080 upper rows, never its tangent or stiffness.
A change in kernel settings identifies a numerical experiment, not a cause.
"""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import traceback

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
CASE='observe-H020-K12-to-K24-control-columns-and-origin-of-raw-differences'
FIXED={
    "provider": [
        "scripts/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.py",
        "48542cb87e8c183e802b716116b9f1ea13d9474b78fc8a73ca006cb4c8589db8"
    ],
    "source_plan": [
        "parameters/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.json",
        "d89bfe3b36b3741f9ac63ec35878700462bc189a4681e227a5011c6c01d8d830"
    ],
    "comparison": [
        "results/runs/48530552693/extension-1-cache-H020-free295-original-K12-through-K36-native-frame/output/H020_free295_K12_to_K36_observed_original_natural_inputs.json",
        "47c3184ab7c8e144ad08d0aa89c32b6c97292bb86a1f2795cafe4d056dc17b4a"
    ],
    "storage": [
        "scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py",
        "c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"
    ],
    "literal_plan": [
        "parameters/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.json",
        "f4b25eac3585567bfc2757f658c35170c12fdc1239ac0eac38b3e19152c885cd"
    ],
    "literal_observed": [
        "results/runs/48485303681/extension-1-cache-H080-M24-36-natural/output/H080_cache_fresh_and_literal_M24_controls.json",
        "85cac6677bfb7141e8ee2e96127ae9d0dbe7d26ac54b2e71139b22030ce4c324"
    ]
}
OBSERVED='observed_H020_original_F15_and_phase_control_columns.json'


def check(ok,why):
    if not ok:
        raise ValueError(why)


def source(ref):
    p=(BASE/ref[0]).resolve()
    check(p.is_relative_to(BASE) and sha256(p.read_bytes()).hexdigest()==ref[1],
          'Changed source '+ref[0])
    return p


def read(ref):
    return json.loads(source(ref).read_bytes())


def module(ref):
    p=source(ref)
    m=importlib.import_module(p.stem)
    check(p==Path(m.__file__).resolve(),'Different source module '+p.stem)
    return m


def save(path,v):
    data=(json.dumps(v,allow_nan=False,separators=(',',':'))+'\n').encode()
    check(len(data)<96000,'Oversized control record')
    dest=path.with_suffix('.pending')
    dest.write_bytes(data)
    dest.replace(path)


def selection(np,rows,label):
    k=int(label[-2:])
    n=27 if label in ('phase16','K20','K24') else 15
    ids=np.r_[np.arange(3528).reshape(49,24,3)[:17,:k,:].ravel(),3528:3528+n]
    check(len(ids)==51*k+n and len(np.unique(ids))==len(ids),'Different F15 column inclusion')
    return np.ascontiguousarray(rows[:6,ids])


def literal(a,storage):
    import numpy as np
    old=storage.signed(FIXED['literal_plan'])
    check(old['entry']==FIXED['storage'],'Different literal provider')
    docs,_=storage.documents(old)
    kept=np.r_[0:2952,3528:3555]
    added=np.arange(2952,3528)
    _,A,ref=storage.literal_M24_controls(a,docs,kept,added)
    check(A.shape==(7,3555),'Different synchronized rows')
    return A,ref


def direct_rows(shell,A):
    import numpy as np
    from q151_ritz import D
    grid=shell.grid
    ids=np.flatnonzero((grid.d<=.1*D)&(grid.side>0))
    weight=shell.weights[ids].copy();weight/=weight.sum()
    points=grid.y0[0,ids]
    center=points-np.sum(weight[...,None]*points,axis=(0,1))
    directions=[np.broadcast_to(v,points.shape) for v in np.eye(3)]
    directions.extend(np.cross(v,center) for v in np.eye(3))
    b=shell.basis
    phi=b.B[0][ids,None,:,:]*b.H[0][None,:,:,None]
    face=[]
    for v in directions:
        f=v*weight[...,None]
        base=np.einsum('rumj,ruc->mjc',phi,f,optimize=False).ravel()
        extra=[float(np.sum(column[0,ids]*f)) for column in b.extra]
        face.append(np.r_[base,extra])
    direct=np.array(face)
    row_errors=np.linalg.norm(A-direct,axis=1)/np.linalg.norm(A,axis=1)
    return direct,row_errors



def settings(a):
    q=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=read(q)
    check(p==dict(entry=[str(HERE.relative_to(BASE)),sha256(HERE.read_bytes()).hexdigest()],
                  case=CASE,fixed=FIXED,targets=['K12','K16','phase16','bulk20','K20','bulk24','K24'],
                  stage='natural control matrices only') and os.environ['CASE']==CASE,
          'Different historical control assignment')
    return q,p


def candidate(a):
    import numpy as np
    from contact_resume_4f20805d import freeze
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    from contact_F15_append_direct_midphases_4f20805d import build
    from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
    _,p=settings(a)
    solver=module(FIXED['provider'])
    storage=module(FIXED['storage'])
    r,_=solver.request(FIXED['source_plan'])
    root,manifest,expected=solver.registrations(r)
    earlier=read(FIXED['comparison'])
    check(expected==earlier['expected'] and earlier['first_difference']['stage']=='K12',
          'Earlier input diagnosis changed')
    A=np.load(a.grid_dir/'verified_controls.npy',allow_pickle=False)
    check(storage.raw(A)==read(FIXED['literal_observed'])['literal_raw'],'Different measured M24 upper rows')
    pth=a.out/('H020_natural_control_rows_'+a.child+'.json')
    trial=dict(execution=a.child,complete=False,field_solves=0,stiffness_matrices=0,observations=[],
               threads={k:os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS',
                        'MKL_NUM_THREADS','OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})
    save(pth,trial)
    for name,expected_hash in root['geometry'].items():
        check(storage.digest(a.cache/name)==expected_hash,'Different geometry data')
    with TemporaryDirectory(prefix='q151-natural-columns-') as td:
        prev=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        meta=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),prev)
        check(meta['actual_files_match_signed'],'Unregistered material source')
        trial['version']={k:meta[k] for k in ('python','numpy','scipy')}
        trial['matrix_implementation']=np.show_config(mode='dicts').get('Build Dependencies',{}).get('blas',{}).get('openblas configuration')
        geometry=Q151Geometry.from_cache(a.cache)
        grid=a.grid_dir/('only_natural_columns_'+a.child)
        grid.mkdir(parents=True,exist_ok=False)
        def new(k,geo):
            shell=FreeShell(a.cache,16,128,k,8,.2,grid_dir=grid)
            shell._geom=geo
            return shell
        def examine(label,sh):
            ref=selection(np,A,label)
            measured=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
            check(measured.shape==ref.shape==(6,sh.size) and np.isfinite(measured).all(),'Different control-row shape')
            direct,rel=direct_rows(sh,measured)
            check(direct.shape==ref.shape and all(np.linalg.matrix_rank(x)==6 for x in (direct,measured,ref)),
                  'Incomplete pose constraint rows')
            def subspace(X,Y):
                a=np.linalg.qr(X.T,mode='reduced')[0]
                b=np.linalg.qr(Y.T,mode='reduced')[0]
                return float(np.linalg.norm(a-b@(b.T@a),ord=2))
            pose=dict(direct=storage.raw(direct),ranks=[6,6,6],
                measured_vs_direct=rel.tolist(),
                literal_vs_direct=(np.linalg.norm(ref-direct,axis=1)/np.linalg.norm(ref,axis=1)).tolist(),
                measured_vs_direct_sine=subspace(measured,direct),
                literal_vs_direct_sine=subspace(ref,direct),
                fresh_vs_literal_sine=subspace(measured,ref))
            diff=measured-ref
            bits=(ref.view('u8')!=np.ascontiguousarray(measured).view('u8'))
            fresh,other,target=storage.raw(measured),storage.raw(ref),expected[label]['A']
            cols=51*sh.K
            obs=dict(stage=label,pose=pose,shape=list(ref.shape),registered=target,fresh=fresh,from_literal=other,
                     fresh_matches=fresh==target,literal_matches=other==target,
                     fresh_minus_literal_absmax=np.max(abs(diff),axis=1).tolist(),
                     fresh_minus_literal_relative_l2=(np.linalg.norm(diff,axis=1)/np.linalg.norm(ref,axis=1)).tolist(),
                     differing_values=[int(np.count_nonzero(v)) for v in
                       (bits[:,:cols],bits[:,cols:cols+15],bits[:,cols+15:])],
                     changed_enrichment_columns=np.flatnonzero(bits[:,cols:].any(axis=0)).tolist())
            trial['observations'].append(obs)
            save(pth,trial)
        sh=new(12,geometry)
        g=sh.grid
        trial['K12_grid']={k:storage.raw(getattr(g,k)) for k in earlier['K12_inputs']['grid']}
        trial['K12_preassembly']={k:[storage.raw(v) for v in getattr(sh.basis,k)] for k in ('B','H','extra')}
        trial['K12_weights']=storage.raw(sh.weights)
        trial['fresh_K12_data_equal_642']=dict(**trial['K12_preassembly'],weights=trial['K12_weights'],
                                               grid=trial['K12_grid'])==earlier['K12_inputs']
        examine('K12',sh)
        inp=new(16,geometry)
        examine('K16',inp)
        tiled=TiledGeometry(geometry)
        inp._geom=tiled
        fine=shared_shell(inp)
        build(inp,fine,tiled)
        examine('phase16',fine)
        for k in (20,24):
            label='K%d'%k
            bulk=new(k,tiled)
            examine('bulk%d'%k,bulk)
            name='contact_H020_phase_'+('' if k==20 else label+'_')+'radial_chart_4f20805d'
            chart=importlib.import_module(name)
            check(Path(chart.__file__).resolve()==BASE/'scripts'/(name+'.py'),'Unverified phase chart')
            fine,kept,added=chart.enrich_radial_chart(fine,bulk)
            examine(label,fine)
        check([row['stage'] for row in trial['observations']]==p['targets'],'Missing controls')
        trial['complete']=True
        save(pth,trial)

def run(a):
    q,p=settings(a)
    import numpy as np
    storage=module(FIXED['storage'])
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    dst=a.out/OBSERVED
    receipt=dict(request=q,case=CASE,run=int(os.environ['GITHUB_RUN_ID']),commit=os.environ['GITHUB_SHA'],
                 entry=p['entry'],original=FIXED,controls=[],new_physical_fields=0,
                 integration_actions=0,eligible_for_old_force_gate=False)
    def flush():
        save(dst,receipt)
    flush()
    try:
        A,ref=literal(a,storage)
        check(storage.raw(A)==read(FIXED['literal_observed'])['literal_raw'],'Different retained seven rows')
        receipt['literal_record']=ref
        receipt['A3555_raw']=storage.raw(A)
        np.save(a.grid_dir/'verified_controls.npy',A,allow_pickle=False)
        trials={'current':{}}
        features=np._core._multiarray_umath.__cpu_features__
        receipt['features']={k:bool(features.get(k)) for k in ('AVX','AVX2','FMA3','AVX512F')}
        if features.get('AVX2') and features.get('FMA3'):
            trials['haswell']={'OPENBLAS_CORETYPE':'Haswell'}
        if features.get('AVX512F'):
            trials['avx2_numpy']={'NPY_DISABLE_CPU_FEATURES':'AVX512F'}
            if 'haswell' in trials:
                trials['avx2_both']=dict(trials['haswell'],**trials['avx2_numpy'])
        receipt['tested_kernel_requests']=trials
        flush()
        for name,overrides in trials.items():
            raw_argv=[sys.executable,str(HERE),'--child',name]
            for key in ('plan','plan_sha256','cache','out','grid_dir'):
                raw_argv.extend(['--'+key.replace('_','-'),str(getattr(a,key))])
            mark=dict(name=name)
            receipt['controls'].append(mark)
            flush()
            task=subprocess.run(raw_argv,env=dict(os.environ,**overrides),timeout=900,check=False)
            mark['exit']=task.returncode
            path=a.out/('H020_natural_control_rows_'+name+'.json')
            if path.exists():
                mark['record']=[path.name,path.stat().st_size,storage.digest(path)]
                data=json.loads(path.read_bytes())
                mark['complete']=data['complete']
                mark['target_matches']={x['stage']:[x['fresh_matches'],x['literal_matches']]
                                        for x in data['observations']}
            flush()
        receipt['complete']=all(row.get('complete') and row['exit']==0 for row in receipt['controls'])
        flush()
        check(receipt['complete'],'Not all angular/radial control probes completed')
    except Exception as exc:
        receipt.update(error=str(exc)[:750],trace=traceback.format_exc()[-1900:])
        flush()
        raise

if __name__=='__main__':
    for key in ('OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
        os.environ[key]='1'
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--child',choices=('current','haswell','avx2_numpy','avx2_both'))
    a=parser.parse_args()
    if a.child is None:
        run(a)
    else:
        try:
            candidate(a)
        except Exception as exc:
            path=a.out/('H020_natural_control_rows_'+a.child+'.json')
            record=json.loads(path.read_bytes()) if path.is_file() else dict(execution=a.child,observations=[])
            record.update(complete=False,error=str(exc)[:650],trace=traceback.format_exc()[-2500:])
            save(path,record)
            raise
