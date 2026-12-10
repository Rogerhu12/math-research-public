"""H150 fixed-free 80: recover retained radial and angular reference directions only.

Use the exact K12 seed, signed full matrices at M20 and M28, and the original
per-level control, stiffness and direction blocks. No displacement solve.
"""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
OUT='H060_measured_recovery_from_K12_to_the_two_angular_parents.json'
RADIAL=["parameters/H060_F15_radial_frame_matrices_at_the_original_source_registrations_4f20805d.json","258a69c01a61d4bd4d910fe87e02a603f51889505aac9df2204de44ccebc5496"]
ANGULAR=["parameters/H060_F15_angular_frame_matrices_at_the_five_original_source_registrations_4f20805d.json","f52da6ee568d0117df93b27480130067b476f1743aa3324f8117bf18f4bbb005"]
STORAGE=["scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py","c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"]
need=io.require


def raw(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def original(bank,ref):
    return io.signed_member(bank,[ref['file'],ref['bytes'],ref['sha256']])


def initial(a,s,r):
    arc=s['archive']
    storage=io.module(STORAGE)
    with ZipFile(storage.archive_to(s,a.grid_dir/'original_seed')) as pack:
        need(len(set(pack.namelist()))==len(pack.namelist()),'Duplicate seed member')
        c=json.loads(original(pack,s['catalog']))
        first=c['stages'][0]
        need(c['execution']['source_commit']==arc['source_commit'] and
             int(c['execution']['run_id'])==arc['run_id'] and first['complete']
             and first['stage']=='K12_M8','Changed previously accepted reference')
        index=json.loads(original(pack,first['index']))
        seed={}
        for name in ('A','H0','W'):
            item=index['matrices'][name]
            parts=[]
            cursor=0
            for block in item['parts']:
                with np.load(BytesIO(original(pack,block)),allow_pickle=False) as file:
                    val=file['values'].copy()
                need(block['first']==cursor and block['stop']==cursor+len(val) and
                     raw(val)==block['raw_sha256'] and val.dtype==np.float64,'Changed seed block')
                parts.append(val)
                cursor+=len(val)
            seed[name]=np.vstack(parts)
            need(raw(seed[name])==item['raw_sha256']==first['matrices'][name]==r['seed'][name],
                 'Mismatched original seed matrix '+name)
    return seed


def match(target,key,x):
    if target[key] is not None and raw(x)!=target[key]:
        return False
    if key!='A' and target['blocks']:
        stride=target['source_rows_per_member']
        need([row[0] for row in target['blocks']]==list(range(0,len(x),stride)),'Missing original block')
        return all(raw(x[row[0]:row[0]+stride])==row[1 if key=='W' else 2] for row in target['blocks'])
    return target[key] is not None


def code(ref):
    return io.module([ref[0],ref[-1]])


def stages(r,g):
    return r['stages']+g['stages']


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


def delivery(a,p,g):
    provider=io.doc(p['producer'])
    metric=io.module(p['metric_reader'])
    low=io.module(p['low'])
    io.FIXED={r['path']:r for r in provider['fixed_sources']+p['inputs']}
    io.CACHE=a.grid_dir/'sources'
    io.CACHE.mkdir(exist_ok=True,parents=True)
    A,H=metric.original_inputs(p['reference'],a.grid_dir)
    source=io.module(provider['transport'])
    reg=provider['completed_natural_stage']['archive']
    other=io.doc(low.OBS)
    need(other['archive_read_complete'] and reg['archive_id']==16307489998,
         'Different stored second natural assembly')
    previous,_=low.current_source(low.archive(source,reg,a.grid_dir/'second_assembly'),
                                  other['natural_matrix_comparison']['observed'])
    A20,_=low.low_source(low.archive(source,provider['M20_archive'],a.grid_dir/'low'),
                         io.doc(provider['copied_M20']))
    keep=np.r_[0:2952,4104:4119]
    need(match(g['stages'][2]['target'],'H0',previous[np.ix_(keep,keep)]) and
         raw(A20)==g['stages'][2]['target']['A'],'Different original M20 reference')
    return A,H,previous,A20


def send(folder,level,values):
    for k,x in values.items():
        np.save(folder/(str(level)+'_'+k+'.npy'),x,allow_pickle=False)


def take(folder,level):
    return {k:np.load(folder/(str(level)+'_'+k+'.npy'),allow_pickle=False)
            for k in ('A','H0','W')}



def generate(a,p,r,g):
    index=a.stage
    item=stages(r,g)[index-1]
    expect=item['target']
    k,m=expect.get('k',24),expect['m']
    previous=r['seed'] if index==1 else stages(r,g)[index-2]['target']
    name='step_%02d_'%index+a.profile
    progress=dict(K=k,M=m,profile=a.profile,ready=False)
    def update():io.save(a.grid_dir/(name+'.json'),progress)
    update()
    last=take(a.grid_dir,index-1)
    need(all(match(previous,key,x) for key,x in last.items()),'Invalid input matrix for stage')
    for h in ('A','H0'):
        path=a.grid_dir/(str(index)+'_'+h+'.npy')
        if path.is_file():
            values=np.load(path,allow_pickle=False)
            need(match(expect,h,values),'Different prior matching block')
    freezer=io.module(p['freezer'])
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    prior=io.doc(p['manifest'])
    for label,h in prior['source_fields_sha256'].items():
        need(io.digest(a.cache/label)==h,'Different original geometry')
    work=a.grid_dir/('grid_'+a.profile)
    work.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix='H060_nested_') as td:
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
            sh=FreeShell(a.cache,16,128,k,m,.6,grid_dir=work)
            sh._geom=geom
            return sh
        old=make(previous.get('k',24),previous['m'])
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
        op=code(item['map'])
        indices=code(item.get('indices',item['map']))
        kept,added=indices.coordinate_indices(old,fine)
        W,nest=op.nested_tangent(old,fine,last['A'],last['W'],A,kept,added)
        need(W.shape==(expect['size'],expect['allowed']) and np.array_equal(W[kept,:last['W'].shape[1]],last['W'])
             and np.isfinite(W).all(),'Different nested columns')
        progress.update(W=raw(W),ready=match(expect,'W',W),columns=W.shape[1],
                        relative_restriction=float(nest['relative_H0_restriction']))
        if progress['ready']:send(a.grid_dir,index,dict(W=W))
        update()


def load_banks(a,p,r,g,result):
    seed=initial(a,p['seed'],r)
    send(a.grid_dir,0,seed)
    result['matched_seed']={k:raw(v) for k,v in seed.items()}
    A,H,other,A20=delivery(a,p,g)
    parent={}
    for i,item in enumerate(stages(r,g),1):
        target=item['target']
        k,m=target.get('k',24),target['m']
        columns=np.r_[np.arange(4104).reshape(57,24,3)[:2*m+1,:k].ravel(),4104:4119]
        need(len(columns)==target['size'],'Different nested coordinate layout')
        aligned=A[:,columns].copy()
        if m==20:aligned=A20
        entry={}
        if match(target,'A',aligned):
            entry['A']='registered M20' if m==20 else 'registered M28 restriction'
            send(a.grid_dir,i,dict(A=aligned))
        for source,matrix in [('registered M28',H),('earlier M28',other)]:
            block=matrix[np.ix_(columns,columns)]
            if match(target,'H0',block):
                entry['H0']=source+' restriction'
                send(a.grid_dir,i,dict(H0=block))
                break
        parent[str(i)]=entry
    need('H0' in parent['6'] and 'H0' in parent['8'],'Missing original natural inputs')
    result['directly_reusable']=parent


def trial(a,p,r,g,result,flush):
    load_banks(a,p,r,g,result)
    flush()
    base=dict(os.environ)
    avx2=dict(base,OPENBLAS_CORETYPE='Zen',
         NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
    profiles={'native':base,'avx2':avx2}
    for index,item in enumerate(stages(r,g),1):
        done=False
        for mode in ('native','avx2'):
            sub=subprocess.run([sys.executable,str(HERE),*sys.argv[1:],'--stage',str(index),
                                '--profile',mode],env=profiles[mode],check=False)
            path=a.grid_dir/('step_%02d_'%index+mode+'.json')
            row=json.loads(path.read_bytes()) if path.exists() else {}
            result['checks'].append(dict(stage=index,profile=mode,attempt=row,exitcode=sub.returncode))
            flush()
            if sub.returncode or not row.get('ready'):continue
            data=take(a.grid_dir,index)
            need(all(match(item['target'],k,v) for k,v in data.items()),'Different resumed natural basis')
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
                    need(match(item['target'],key,x),'Changed matching input')
                    result['partial'][key]=store_matrix(a.out,'retained_'+key,x)
            return
    result['basis']=store_matrix(a.out,'verified_M28_W',data['W'])
    result['W']=raw(data['W'])
    result['complete']=True


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    need(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)]
         and p['case']==os.environ['CASE'] and p['radial']==RADIAL and p['angular']==ANGULAR,
         'Different reference basis request')
    r,g=io.doc(RADIAL),io.doc(ANGULAR)
    need([t['target']['allowed'] for t in stages(r,g)]==[825,1029,1233,1809,2385,2961,3537,4113]
         and r['seed']['allowed']==621 and r['original_parameters']['h']==g['model']['h_mm']==.6,
         'Different fixed 80-degree reference hierarchy')
    if a.stage:
        return generate(a,p,r,g)
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    result=dict(complete=False,plan=ref,run=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
                new_equilibria=0,new_deformed_integrations=0,checks=[],last_success=0)
    def flush():io.save(a.out/OUT,result)
    try:
        trial(a,p,r,g,result,flush)
    except Exception as exc:
        import traceback
        result.update(error=str(exc)[:460],trace=traceback.format_exc()[-2600:])
        raise
    finally:flush()


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','cache','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--stage',type=int,default=0)
    parser.add_argument('--profile',default=None)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
