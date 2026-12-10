"""Reconstruct the original free-pole H080 2961-column base in its actual nesting order.

The terminal control and stiffness are read from the 24 signed M20 row blocks.
No deformed material field, grip step or accepted shell integration is repeated.
"""
from argparse import ArgumentParser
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
NAME='original_H080_free_base_seven_stages.json'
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


def reconstruct(a,t,p,result,flush):
    # Free-pole archived directions do not include the two spring coordinates.
    manifest=io.doc(p['frozen_manifest'])
    for name,h in manifest['source_fields_sha256'].items():
        need(io.digest(a.cache/name)==h,'Different q151 cache')
    terminalA,terminalH=retained(a,p)
    info=io.module(p['freezer'])
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    with TemporaryDirectory(prefix='free_h080_') as folder:
        previous=[Path(n).stem for n in manifest['source_files_sha256'] if Path(n).stem in sys.modules]
        frozen,_=info.freeze(Path(folder),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            import ritz_tangent
            names={Path(k).name:v for k,v in manifest['source_files_sha256'].items() if k.endswith('.py')}
            sources=loaded_sources(frozen,names,(FreeShell,Contact,Experiment,Q151Geometry),previous)
            need(sources['actual_files_match_signed'],'Changed source in natural reference')
            geom=Q151Geometry.from_cache(a.cache)
            old=None
            for item in t['stages']:
                k,m=item['K'],item['M']
                label=item['label']
                expect=item['expected']
                summary=io.doc(item['summary'])
                ids=summary['frame'] if label=='K12' else summary['target_frame_identity']
                need(expect=={name:ids[name+'_sha256'] for name in ('A','W','H0')},
                     'Different signed reference target')
                row=dict(label=label,K=k,M=m,expected=expect,ready=False)
                result['stages'].append(row)
                flush()
                start=time.monotonic()
                fine=FreeShell(a.cache,16,128,k,m,.8,grid_dir=a.grid_dir)
                fine._geom=geom
                live=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
                angular=2*m+1
                kept0=np.r_[np.arange(41*24*3).reshape(41,24,3)[:angular,:k].ravel(),2952:2967]
                Aa=terminalA[:,kept0].copy()
                Ha=terminalH[np.ix_(kept0,kept0)]
                row.update(controls_in_M20=raw(Aa)==expect['A'],stiffness_in_M20=raw(Ha)==expect['H0'])
                if m==20:
                    need(label=='M20' and item['summary']==p['M20_summary'] and
                         row['controls_in_M20'] and row['stiffness_in_M20'],'Different terminal step')
                A=Aa if row['controls_in_M20'] else live
                if row['stiffness_in_M20']:fine._reference=Ha
                row.update(live_control=raw(live),control=raw(A),control_match=raw(A)==expect['A'],
                           largest_control_change=float(np.max(abs(live-A))))
                flush()
                need(row['largest_control_change']<1e-9,'Changed material frame')
                H=fine.reference_stiffness()
                row.update(H0=raw(H),H0_match=raw(H)==expect['H0'],stiffness_seconds=time.monotonic()-start)
                flush()
                if not row['H0_match'] or not row['control_match']:
                    # Keep matching inputs for resumption without repeating a natural integration.
                    if row['H0_match']:row['H0_parts']=store_matrix(a.out,label+'_H0',H)
                    return
                if old is None:
                    ex=Experiment(fine,None,SimpleNamespace(end='free'))
                    need(raw(ex.constraint_rows)==expect['A'],'Different K12 upper controls')
                    W=ex.W
                else:
                    op=io.module(item['mapping'])
                    kept,added=op.coordinate_indices(old,fine)
                    W,meta=op.nested_tangent(old,fine,Ap,Wp,A,kept,added)
                    inc=summary['inclusion']
                    need(meta['old_columns_retained_exact'] and inc['old_columns_retained_exact'] and
                         inc['old_W_sha256']==raw(Wp) and inc['fine_W_sha256']==expect['W'] and
                         np.array_equal(W[kept,:Wp.shape[1]],Wp),'Lost an original column')
                    row['old_dimension']=int(Wp.shape[1])
                    row['new_metric_floor_count']=int(meta['new_metric_floor_count'])
                need(W.shape==(fine.size,fine.size-6) and np.isfinite(W).all(),'Invalid directions')
                row.update(W=raw(W),W_match=raw(W)==expect['W'],columns=W.shape[1],
                           seconds=time.monotonic()-start)
                if not row['W_match']:
                    row['H0_parts']=store_matrix(a.out,label+'_H0',H)
                    return
                row.update(ready=True)
                old,Ap,Wp=fine,A,W
                flush()
            result['basis']=store_matrix(a.out,'M20_W',Wp)
            result['W']=raw(Wp)
            result['complete']=True
        finally:
            if not result['complete'] and 'Wp' in locals():
                result['parent']={k:store_matrix(a.out,'last_'+k,x) for k,x in
                                  (('W',Wp),('A',Ap),('H0',old.reference_stiffness()))}
            sys.path.remove(str(frozen.resolve()))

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
    flush()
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
        ft=np._core._multiarray_umath.__cpu_features__
        result['native']={k:bool(ft.get(k)) for k in ('AVX512F','AVX2','FMA3')}
        result['dispatch']={k:os.getenv(k) for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')}
        reconstruct(a,t,p,result,flush)
    except Exception as exc:
        result.update(error=str(exc)[:450],trace=traceback.format_exc()[-2940:])
        raise
    finally:flush()


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
