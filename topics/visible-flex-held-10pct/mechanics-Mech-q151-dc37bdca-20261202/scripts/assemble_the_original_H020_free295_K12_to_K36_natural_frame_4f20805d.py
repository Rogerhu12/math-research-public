"""Reassemble only the original stress-free F15, phase and radial inputs.

The archive is usable only with the registered A/W/H0 bytes at every consumed
stage. The historical 1859 equilibrium is not an input and is never solved.
"""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H020-recover-original-1863-by-1857-free295-native-frame-v1'
CASE='cache-H020-free295-original-K12-through-K36-native-frame'
OUTPUT='H020_free295_K12_to_K36_observed_original_natural_inputs.json'
STORAGE=["scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py","c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"]
PROGRESS=["results/runs/47498768423/extension-1-contact-H020-soft-free-out295-actual-K32-to-K36-phase-fine-1859/output/progress.json","290e20b6f63db56d2d7888c8e65b94012b03356b19325e53f8ed92f8ed6090a8"]
TERMINAL=["parameters/contact_H020_out295_K36_membrane_peak_windows_4f20805d.json","7b1519b3dd33aac7cc5b0a55a5ac0b7832bfe5dec64bea4ab4050c3c632c300b"]
SOURCE16={"source":"047f29800add3614d7678fd9a26c4ee896931198","path":"results/runs/47191054342/extension-1-contact-H020-compliant-free-out295-K12-to-K16/output/ritz_summary.json","bytes":58635,"sha256":"085fe4f50a76784ee9a950005d40cbe8643a6f89b533f18246e11497a257fe2a","git_blob":"4c6689e383109a97d8191126f8b6d46d090c3042","field":"target_frame_identity","value":{"A_sha256":"8c5408997faafad6036038f4a9cce55cb32a64b809287b6156621d29575edd50","W_sha256":"8f348e5e30316448d7811b2c50519bc7ea9fbb14860e1fff9d397a547788e85a","H0_sha256":"69b61ccf26c7b8f2a03b3626b778e18a97dd5df6c190ac98d3b67bf4ae5a2ab3"}}
TABLE=['K12','K16','phase16','bulk20','K20','bulk24','K24','K28','K32','K36']


def require(ok,reason):
    if not ok: raise ValueError(reason)


def signed_file(ref):
    path=(BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest()==ref[1],
            'Different fixed source '+ref[0])
    return path


def doc(ref):
    return json.loads(signed_file(ref).read_bytes())


def module(ref):
    path=signed_file(ref)
    value=importlib.import_module(path.stem)
    require(Path(value.__file__).resolve()==path,'Different source import '+path.name)
    return value


def entry():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def request(ref):
    p=doc(ref)
    require(p['schema']==SCHEMA and p['entry']==entry() and p['case']==CASE and
            p['storage']==STORAGE and p['sources']['progress']==PROGRESS and
            p['sources']['terminal']==TERMINAL and p['registered_K16_summary']==SOURCE16,
            'Different natural-frame registration')
    jpath=signed_file(ref).with_name(Path(ref[0]).stem+'_job.json')
    job=[jpath.relative_to(BASE).as_posix(),sha256(jpath.read_bytes()).hexdigest()]
    require(doc(job)==dict(name=CASE,script=HERE.name,args=[
        '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}']),
        'Different numerical-input job')
    return p,job


def registrations(p):
    refs=p['sources']
    d={key:doc(ref) for key,ref in refs.items()}
    require(len(p['implementations'])==len({r[0] for r in p['implementations']}),
            'Repeated implementation')
    files={signed_file(ref).name:ref[1] for ref in p['implementations']}
    path=d['progress']['model_contract']
    K=(36,32,28,24,20,None,16,16,12)
    lineage=[]
    for k in K:
        require(path.get('K')==k and path.get('M',8)==8 and path.get('h_mm',.2)==.2,
                'Different measured radial parent')
        lineage.append(path)
        path=path.get('parent_contract')
    require(path is None,'Unexpected preceding anchor')
    phase16,origin16,root=lineage[-3:]
    require(root['source']==d['anchor_K12']['anchor']['original_source']==d['phase_plan']['original']
            and root['source']['artifact_id']==15699112427 and (root['gap'],root['end'])==('compliant','free')
            and root['contact']==[48,1536,128.,1.] and
            root['geometry']==d['frozen']['source_fields_sha256'] and
            all(d['frozen']['source_files_sha256']['scripts/'+name]==v for name,v in root['model'].items()) and
            refs['frozen']==[d['freeze_request']['frozen_model_manifest'],d['freeze_request']['frozen_model_manifest_sha256']],
            'Different registered six-source shell or original four geometric fields')
    require(root['producer_sha256']==files['contact_thin_compliant_historical_sources_4f20805d.py']
            and origin16['producer_sha256']==d['phase_plan']['anchor']['producer_sha256']==files['contact_thin_compliant_history_K12_K16_4f20805d.py']
            and phase16['producer_sha256']==files['contact_measured_soft_midphase_4f20805d.py']
            and phase16['direct_append_sha256']==files['contact_F15_append_direct_midphases_4f20805d.py']
            and SOURCE16['sha256']==d['phase_plan']['anchor']['summary_sha256']
            and d['K20exact']['original_producer_sha256']==files['contact_H020_actual_direct_phase_radial_K16_K20_4f20805d.py']
            and d['K20exact']['original_plan_sha256']==refs['K20request'][1]
            and refs['phase_reference']==[d['K20request']['reference_plan'],d['K20request']['reference_plan_sha256']],
            'Different direct phase or original radial K20 source')
    names=('A','W','H0')
    def targets(obj):
        return {n:obj[n+'_sha256'] for n in names}
    def bulk(obj):
        return {n:obj['target_frame_identity'][n+'_sha256'] for n in ('A','H0')}
    out={'K12':targets(root),'K16':targets(SOURCE16['value']),
         'phase16':targets(d['phase_reference']['phase_K16']['target_frame_identity']),
         'bulk20':bulk(d['phase_reference']['bulk_K20']),'bulk24':bulk(d['K24request']['bulk_K24']),
         'K36':targets(d['terminal']['frame_identity'])}
    require(out['K12']==targets(d['anchor_K12']['anchor']['physical_frame'])
            and all(out['phase16'][n]==lineage[5][n] for n in names)
            and d['terminal']['anchor']['artifact_id']==15927187326 and
            d['progress']['origin']==d['K36request']['anchor'],'Different original frame chain')
    for i,k in enumerate(K[:5]):
        c=lineage[i]
        reg=d['K%drequest'%k]
        require(c['phase_columns']==27 and c['source_parent_sha256']==reg['anchor']['summary_sha256']
                and c['producer_sha256'] in files.values(),'Different measured parent for K%d'%k)
        if k>20:
            prior='K%d'%(k-4)
            field='source_'+prior
            require(refs[prior+'request']==[reg[field+'_plan'],reg[field+'_plan_sha256']],
                    'Different intervening plan for '+prior)
            out[prior]=targets(reg[field+'_frame'])
    require(out['K20']==targets(d['K20exact']['checkpoint']['target_frame_identity']),
            'Different original K20 checkpoint')
    for i,label in enumerate(('K36','K32','K28','K24','K20',None,'phase16','K16','K12')):
        if label:
            require(all(lineage[i][n+'_sha256']==out[label][n] for n in ('A','W')),
                    'Different progress signature at '+label)
    return root,d['frozen'],out


def assemble(a,root,manifest,expected,record,flush,storage):
    from contact_resume_4f20805d import freeze
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
    from contact_F15_append_direct_midphases_4f20805d import build,complete_allowed
    from contact_F15_ritz_order_map_4f20805d import coordinate_indices,nested_tangent
    from contact_F15_30deg_fine_4f20805d import raw
    for name,expected_hash in root['geometry'].items():
        require(storage.digest(a.cache/name)==expected_hash,'Different original geometric input '+name)
    start=time.monotonic()
    def guard():
        if time.monotonic()-start>120*60:
            raise TimeoutError('Original reference-only assembly budget')
    def step(name):
        record['stage']=name
        flush()
        guard()
    def observe(label,shell,A,W=None,N=None):
        H=shell.reference_stiffness()
        fields=dict(A=A,H0=H) if W is None else dict(A=A,W=W,H0=H)
        n=shell.size
        require(set(fields)==set(expected[label]) and A.shape==(6,n) and H.shape==(n,n)
                and (W is None or W.shape==(n,n-6)) and all(
                    v.dtype==np.float64 and np.isfinite(v).all() for v in fields.values()),
                'Unexpected native arrays at '+label)
        actual={k:raw(v) for k,v in fields.items()}
        match={k:v==expected[label][k] for k,v in actual.items()}
        row=dict(stage=label,coordinates=n,shapes={k:list(v.shape) for k,v in fields.items()},
                 raw=actual,registered=expected[label],equal=match,
                 elapsed_s=time.monotonic()-start,native_checks=N)
        record['checks'].append(row)
        if not all(match.values()):
            record['first_difference']=dict(stage=label,fields=[k for k in match if not match[k]])
        flush()
        require(all(match.values()),'Historical native input not reproduced: '+label)
        return fields
    def grid_proof(s):
        g=s.grid
        return dict(grid={k:raw(getattr(g,k)) for k in
            ('q','u','d','dq','dqq','side','w','polar','polq','polqq','y0')},
            B=[raw(v) for v in s.basis.B],H=[raw(v) for v in s.basis.H],
            extra=[raw(v) for v in s.basis.extra],weights=raw(s.weights))
    step('freeze original shell')
    with TemporaryDirectory(prefix='H020-natural-K36-') as td:
        previous=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,upstream=freeze(Path(td),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            import ritz_tangent
            modules=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
            require(modules['actual_files_match_signed'] and
                    all(storage.digest(frozen/name)==h for name,h in root['model'].items()),
                    'Different original model sources')
            record.update(loaded=modules,upstream=upstream,field_sources=root['geometry'],
                          frozen_commit=manifest['source_commit'],
                          dispatch={k:os.environ.get(k) for k in
                          ('NPY_DISABLE_CPU_FEATURES','NPY_ENABLE_CPU_FEATURES','OPENBLAS_CORETYPE',
                           'BLIS_ARCH_TYPE','MKL_DEBUG_CPU_TYPE','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS',
                           'OMP_NUM_THREADS','MKL_NUM_THREADS')})
            grid=a.grid_dir/'original_H020_free295_empty_grid'
            grid.mkdir(parents=True,exist_ok=True)
            require(not any(grid.iterdir()),'Nonempty first native grid')
            geometry=Q151Geometry.from_cache(a.cache)
            def base(k,geo):
                sh=FreeShell(a.cache,16,128,k,8,.2,grid_dir=grid)
                sh._geom=geo
                return sh
            def upper(sh):
                return sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
            step('K12')
            coarse=base(12,geometry)
            ex=Experiment(coarse,None,SimpleNamespace(end='free'))
            record['K12_inputs']=grid_proof(coarse)
            cur=observe('K12',coarse,ex.constraint_rows,ex.W)
            del ex
            step('K16')
            orig16=base(16,geometry)
            kept,added=coordinate_indices(coarse,orig16)
            A=upper(orig16)
            W,inc=nested_tangent(coarse,orig16,cur['A'],cur['W'],A,kept,added)
            cur=observe('K16',orig16,A,W,inc)
            del coarse
            step('phase16')
            tiled=TiledGeometry(geometry)
            orig16._geom=tiled
            fine=shared_shell(orig16)
            basis=build(orig16,fine,tiled,lambda _:guard())
            require((basis['old_size'],basis['fine_size'])==(831,843),'Different direct phase additions')
            record['phase_order']=basis['appended_order']
            record['phase_inputs']=grid_proof(fine)
            A=upper(fine)
            kept,added,W,inc=complete_allowed(orig16,fine,cur['A'],cur['W'],A)
            cur=observe('phase16',fine,A,W,inc)
            for k in (20,24,28,32,36):
                label='K%d'%k
                step(label)
                stem='contact_H020_phase_'+('' if k==20 else label+'_')+'radial_chart_4f20805d'
                chart=importlib.import_module(stem)
                require(Path(chart.__file__).resolve()==BASE/'scripts'/(stem+'.py'),
                        'Different radial chart source')
                old=fine
                plain=base(k,tiled)
                fine,kept,added=chart.enrich_radial_chart(old,plain)
                require(len(added)==204 and len(kept)==old.size and fine.size==51*k+27,
                        'Wrong Cartesian partition')
                if k<=24:
                    # The old direct-phase producers consumed only the A and H0 arrays
                    # of the separate 15-enrichment bulk. Its W was not an input.
                    bulk=observe('bulk%d'%k,plain,upper(plain))
                    registered_A,metric=chart.complete_native_metric(fine,cur['A'],cur['H0'],
                                                                    bulk['A'],bulk['H0'])
                    A=upper(fine)
                    require(max(np.linalg.norm(A-registered_A,axis=1)/
                                np.linalg.norm(registered_A,axis=1))<2.e-10,
                            'Different signed phase rows')
                    del bulk,registered_A
                else:
                    A=upper(fine)
                    require(max(np.linalg.norm(A[:,kept]-cur['A'],axis=1)/
                                np.linalg.norm(cur['A'],axis=1))<2.e-10,
                            'Different retained control rows')
                    metric=chart.complete_native_metric(fine,cur['A'],cur['H0'],guard)
                W,inc=nested_tangent(old,fine,cur['A'],cur['W'],A,kept,added)
                cur=observe(label,fine,A,W,dict(inclusion=inc,metric=metric))
                del plain
            return cur
        finally:
            sys.path.remove(str(frozen.resolve()))


def verify(record,expected):
    rows=record['checks']
    require([v['stage'] for v in rows]==TABLE and record['first_difference'] is None,
            'Missing original frame stage')
    for row in rows:
        expect=expected[row['stage']]
        require(row['registered']==row['raw']==expect and row['equal']=={k:True for k in expect},
                'Unverified original input')
    require(record['terminal_raw']==expected['K36'] and
            set(record['matrices'])=={'A','W','H0'} and
            all(v['raw_sha256']==record['terminal_raw'][k] for k,v in record['matrices'].items()),
            'Incomplete registered terminal frame')


def run(a):
    storage=module(STORAGE)
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    a.out.mkdir(parents=True,exist_ok=True)
    record=dict(schema=SCHEMA,entry=entry(),plan=ref,case=os.environ['CASE'],
                run_id=os.environ['GITHUB_RUN_ID'],source_commit=os.environ['GITHUB_SHA'],
                attempt=os.environ['GITHUB_RUN_ATTEMPT'],stage='registered source checks',
                checks=[],first_difference=None,cache_ready=False,
                old_K36_equilibrium_read=False,accepted_equilibrium_solves=0,
                deformed_material_integrations=0,new_stationarity_decisions=0)
    def flush():
        storage.save(a.out/OUTPUT,record)
    try:
        p,job=request(ref)
        require(record['case']==CASE,'Different requested job')
        root,manifest,expected=registrations(p)
        record.update(job=job,progress=PROGRESS,K16_registration=SOURCE16,
                      K16_source_role='Signed target hash transcription; the old job is not executed.',
                      original_frame=TERMINAL,expected=expected)
        flush()
        result=assemble(a,root,manifest,expected,record,flush,storage)
        record['stage']='store exact native frame'
        record['terminal_raw']={k:storage.raw(v) for k,v in result.items()}
        record['matrices']={k:storage.matrix_write(a.out,k,v) for k,v in result.items()}
        verify(record,expected)
        record.update(stage='original native frame recovered',cache_ready=True)
        flush()
    except Exception as exc:
        record.update(cache_ready=False,error_type=type(exc).__name__,error=str(exc)[:1000],
                      traceback=traceback.format_exc()[-3300:])
        flush()
        raise


def open_reference(args,binding,guard):
    """Verified arrays only; the consuming solver supplies its own current measured state."""
    storage=module(STORAGE)
    p,job=request(binding['plan'])
    require(job==binding['job'],'Different original natural archive job')
    _,_,expected=registrations(p)
    arc=binding['archive']
    require(set(arc)=={'run_id','source_commit','job_id','archive_name','archive_sha256',
                       'archive_id','archive_bytes'} and all(arc[k] for k in arc),
            'Incomplete archive binding')
    witness=doc(binding['report'])
    require(witness['schema']==SCHEMA and witness['entry']==entry() and
            witness['plan']==binding['plan'] and witness['job']==job and witness['case']==CASE and
            witness['run_id']==str(arc['run_id']) and witness['source_commit']==arc['source_commit'] and
            arc['archive_name']=='q151-extension-%d-%d-%s'%(arc['run_id'],int(witness['attempt']),CASE)
            and witness['cache_ready'] is True and witness['expected']==expected,
            'Different original natural archive receipt')
    verify(witness,expected)
    guard()
    path=storage.archive_to(binding,Path(args.grid_dir)/'verified_H020_K36_reference')
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())) and
                z.getinfo(OUTPUT).file_size==signed_file(binding['report']).stat().st_size<100000 and
                z.read(OUTPUT)==signed_file(binding['report']).read_bytes(),'Different cache container')
        out={}
        for key,width,height in [('A',1863,6),('W',1857,1863),('H0',1863,1863)]:
            guard()
            rec=witness['matrices'][key]
            require(rec['shape']==[height,width] and
                    [v['member'] for v in rec['parts']]==[
                       'reference_cache/%s_%d.npz'%(key,j) for j in range(0,height,64)],
                    'Different original native matrix layout')
            out[key]=storage.matrix_read(z,rec)
            require(storage.raw(out[key])==expected['K36'][key],'Different original K36 matrix '+key)
    out['reference_receipt']=dict(provider=entry(),binding=binding,raw=expected['K36'],
         registered_K36_input=TERMINAL,original_equilibrium_loaded=False,
         new_natural_actions=0,accepted_equilibrium_solves=0,deformed_material_integrations=0)
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
