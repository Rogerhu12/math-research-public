"""Reconstruct the original free-pole H080 2961-column base in its actual nesting order.

The terminal control and stiffness are read from the 24 signed M20 row blocks.
No deformed material field, grip step or accepted shell integration is repeated.
"""
from argparse import ArgumentParser
import subprocess
import json
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
NAME='actual_H080_free_seven_dispatches.json'
SOURCE=["parameters/contact_H080_free265_after_635_step_0005_and_1988_tiles_4f20805d.json","74cc9d217fb14665b4e5d4531fa2b0ded9933ed709a8aadb47bf186e9d4f624c"]
need=io.require


def raw(v):
    return sha256(np.ascontiguousarray(v,dtype=np.float64).tobytes()).hexdigest()


def retained(a,p):
    report=io.doc(p['base_copy'])
    need(report['A_H0_verified'] and report['A']['byte_identical'] and not report['W_read']
        and len(report['H0']['copied_donor_blocks'])==24,'Incorrect terminal stiffness source')
    stage=SimpleNamespace(grid_dir=a.grid_dir,out=a.grid_dir/'archive')
    one=dict(p,archives={'base':p['archives']['base']})
    z=io.archives(one,stage,io.module(p['transport']))['base']
    with ZipFile(z) as pack:
        A=io.array(pack,report['A']['output'])
        pieces=[]
        for row in report['H0']['copied_donor_blocks']:
            y=io.array(pack,row['output'])
            need(raw(y)==row['raw_sha256'] and list(y.shape)==row['shape'],'Changed H0 block')
            pieces.append(y)
    H=np.vstack(pieces)
    need(raw(A)==report['A']['actual_raw_sha256'] and raw(H)==report['H0']['raw_sha256'],
         'Changed measured A, H0')
    return A,H

def store_matrix(root,name,values):
    path=root/'original_reference'
    path.mkdir(parents=True,exist_ok=True)
    records=[]
    for start in range(0,len(values),128):
        rows=values[start:start+128]
        output=BytesIO()
        np.savez_compressed(output,values=rows)
        data=output.getvalue()
        need(len(data)<5_000_000,'Matrix block exceeds the local ceiling')
        out=path/(name+'_'+str(start)+'.npz')
        io.write(out,data)
        records.append([out.relative_to(root).as_posix(),len(data),io.digest(out),start,len(rows),raw(rows)])
    return records


def send(folder,level,values):
    for k,x in values.items():
        np.save(folder/(str(level)+'_'+k+'.npy'),x,allow_pickle=False)


def take(folder,level):
    return {k:np.load(folder/(str(level)+'_'+k+'.npy'),allow_pickle=False)
            for k in ('A','H0','W')}


def load_prior(a,t,p,result):
    source=io.doc(t['prior'])
    need(not source['complete'] and source['plan']==t['first_plan'] and
         source['source']==t['archive']['source_commit'],'Different preceding stage')
    n=source['last_success']
    need(n==t['accepted_prefix'] and n<len(t['stages']),'Different length of retained prefix')
    if n or source.get('partial'):
        stage=SimpleNamespace(grid_dir=a.grid_dir,out=a.grid_dir/'preserved')
        use=dict(p,archives={'previous':t['archive']},preserved={})
        z=io.archives(use,stage,io.module(p['transport']))['previous']
        with ZipFile(z) as pack:
            def parts(rows,level,key):
                arrays=[]
                i=0
                for row in rows:
                    x=io.array(pack,row)
                    need(row[3]==i and len(x)==row[4] and raw(x)==row[5],'Changed prefix block')
                    i+=len(x)
                    arrays.append(x)
                v=np.vstack(arrays)
                need(raw(v)==t['stages'][level-1]['expected'][key],'Different original prefix matrix')
                send(a.grid_dir,level,{key:v})
            if n:
                for key in ('A','H0','W'):
                    parts(source['parent'][key],n,key)
            for name,pieces in source.get('partial',{}).items():
                parts(pieces,n+1,name)
    A,H=retained(a,p)
    direct={}
    for index,item in enumerate(t['stages'],1):
        if index<=n:continue
        expect=item['expected']
        order=2*item['M']+1
        cols=np.r_[np.arange(2952).reshape(41,24,3)[:order,:item['K']].ravel(),2952:2967]
        direct[str(index)]=[]
        for key,v in (('A',A[:,cols].copy()),('H0',H[np.ix_(cols,cols)])):
            if raw(v)==expect[key]:
                direct[str(index)].append(key)
                send(a.grid_dir,index,{key:v})
    need(direct['7']==['A','H0'],'Unmatched terminal controls or natural block')
    result.update(first_unresolved=n+1,confirmed_M20_submatrices=direct,checks=[],last_success=n)
    return n


def generate(a,t):
    index=a.stage
    item=t['stages'][index-1]
    expect=item['expected']
    k,m=item['K'],item['M']
    previous=t['stages'][index-2] if index>1 else None
    def match(d,key,v):return d[key]==raw(v)
    name='step_%02d_'%index+a.profile
    progress=dict(K=k,M=m,profile=a.profile,ready=False)
    def update():io.save(a.grid_dir/(name+'.json'),progress)
    update()
    if previous:
        last=take(a.grid_dir,index-1)
        need(all(match(previous['expected'],key,x) for key,x in last.items()),'Different incoming matrix')
    for h in ('A','H0'):
        path=a.grid_dir/(str(index)+'_'+h+'.npy')
        if path.is_file():
            values=np.load(path,allow_pickle=False)
            need(match(expect,h,values),'Different prior matching block')
    freezer=io.module(t['freeze'])
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    prior=io.doc(t['manifest'])
    for label,h in prior['source_fields_sha256'].items():
        need(io.digest(a.cache/label)==h,'Different original geometry')
    work=a.grid_dir/('grid_'+a.profile)
    work.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix='H080_nested_') as td:
        preloaded=[Path(n).stem for n in prior['source_files_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freezer.freeze(Path(td),prior)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        import ritz_tangent
        model={Path(n).name:h for n,h in prior['source_files_sha256'].items() if n.endswith('.py')}
        act=loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),preloaded)
        need(act['actual_files_match_signed'],'Changed active shell')
        geom=Q151Geometry.from_cache(a.cache)
        def make(k,m):
            sh=FreeShell(a.cache,16,128,k,m,.8,grid_dir=work)
            sh._geom=geom
            return sh
        if previous:
            old=make(previous['K'],previous['M'])
            old._reference=last['H0']
        fine=make(k,m)
        path=a.grid_dir/(str(index)+'_A.npy')
        live=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        A=np.load(path,allow_pickle=False) if path.exists() else live
        progress.update(live_A=raw(live),A=raw(A),control_match=match(expect,'A',A),
                        relative_rows=float(max(np.linalg.norm(A-live,axis=1)/np.linalg.norm(A,axis=1))))
        need(progress['relative_rows']<2e-10,'Different upper patch constraints')
        if progress['control_match'] and not path.exists():send(a.grid_dir,index,dict(A=A))
        update()
        path=a.grid_dir/(str(index)+'_H0.npy')
        if path.exists():
            fine._reference=np.load(path,allow_pickle=False)
        H=fine.reference_stiffness()
        progress.update(H0=raw(H),natural_match=match(expect,'H0',H))
        if progress['natural_match'] and not path.exists():send(a.grid_dir,index,dict(H0=H))
        update()
        if not (progress['control_match'] and progress['natural_match']):return
        if previous:
            op=io.module(item['mapping'])
            kept,added=op.coordinate_indices(old,fine)
            W,meta=op.nested_tangent(old,fine,last['A'],last['W'],A,kept,added)
            need(meta['old_columns_retained_exact'] and np.array_equal(W[kept,:last['W'].shape[1]],last['W']),
                 'Different parent columns')
        else:
            # Experiment(end='free') calls whitener with these six signed upper rows.
            W=fine.whitener(A)
        need(W.shape==(fine.size,fine.size-6) and np.isfinite(W).all(),'Invalid row/column shape')
        progress.update(W=raw(W),ready=match(expect,'W',W),columns=W.shape[1])
        if progress['ready']:send(a.grid_dir,index,dict(W=W))
        update()


def reconstruct(a,t,p,result,flush):
    n=load_prior(a,t,p,result)
    flush()
    base=dict(os.environ)
    avx2=dict(base,OPENBLAS_CORETYPE='Zen',
         NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
    profiles={'native':base,'avx2':avx2}
    for index,item in enumerate(t['stages'],1):
        if index<=n:continue
        done=False
        modes=t['preferred_dispatch'][str(index)]
        # The same AVX2-only calculation returned exactly the same nonmatching
        # control rows and stiffness twice. Do not repeat it a third time.
        if index==3 and not result['native']['AVX512F']:
            result['skipped']=dict(stage=index,reason='AVX2 pair already measured',
                                   inputs=t['observed_K20'])
            modes=[]
        for mode in modes:
            sub=subprocess.run([sys.executable,str(HERE),*sys.argv[1:],'--stage',str(index),
                                '--profile',mode],env=profiles[mode],check=False)
            path=a.grid_dir/('step_%02d_'%index+mode+'.json')
            row=json.loads(path.read_bytes()) if path.exists() else {}
            result['checks'].append(dict(stage=index,profile=mode,attempt=row,exitcode=sub.returncode))
            flush()
            if sub.returncode or not row.get('ready'):continue
            data=take(a.grid_dir,index)
            need(all(raw(v)==item['expected'][k] for k,v in data.items()),'Different resumed natural basis')
            result['last_success']=index
            done=True
            break
        if not done:
            if index>1:
                result['parent']={k:store_matrix(a.out,'last_'+k,v) for k,v in
                                  take(a.grid_dir,index-1).items()}
            result['partial']={}
            for key in ('A','H0'):
                path=a.grid_dir/(str(index)+'_'+key+'.npy')
                if path.exists():
                    x=np.load(path,allow_pickle=False)
                    need(raw(x)==item['expected'][key],'Changed matching input')
                    result['partial'][key]=store_matrix(a.out,'retained_'+key,x)
            return
    result['basis']=store_matrix(a.out,'verified_M20_W',data['W'])
    result['W']=raw(data['W'])
    result['complete']=True


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    t=io.doc(ref)
    need(t['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and t['initial']==SOURCE
         and t['case']==os.environ['CASE'] and [z['label'] for z in t['stages']]==
         ['K12','K16','K20','K24','M12','M16','M20'],'Changed reconstruction order')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    result=dict(plan=ref,source=os.environ['GITHUB_SHA'],run=os.environ['GITHUB_RUN_ID'],
                new_shell_equilibria=0,new_deformed_integrations=0,
                stages=[],complete=False)
    def flush():io.save(a.out/NAME,result)
    if not a.stage:flush()
    try:
        p=io.doc(SOURCE)
        io.CACHE=a.grid_dir/'fixed'
        io.CACHE.mkdir(parents=True,exist_ok=True)
        io.FIXED={s['path']:s for s in p['fixed_sources']+t['sources']}
        need(io.signed(p['input_helper'])==Path(io.__file__).resolve() and
             p['frozen_manifest']==t['manifest'] and p['freezer']==t['freeze']
             and p['M20_mapping']==t['stages'][-1]['mapping'],'Different signed model')
        for row in t['stages']:
            io.signed(row['summary'])
            if row['mapping']:io.signed(row['mapping'])
        if a.stage:return generate(a,t)
        ft=np._core._multiarray_umath.__cpu_features__
        result['native']={k:bool(ft.get(k)) for k in ('AVX512F','AVX2','FMA3')}
        result['dispatch']={k:os.getenv(k) for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')}
        reconstruct(a,t,p,result,flush)
    except Exception as exc:
        result.update(error=str(exc)[:450],trace=traceback.format_exc()[-2940:])
        raise
    finally:
        if not a.stage:flush()


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--stage',type=int,default=0)
    parser.add_argument('--profile')
    run(parser.parse_args())
